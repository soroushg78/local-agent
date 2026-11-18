"""Unit tests for Domain Entities and Domain Exceptions."""

from __future__ import annotations

import pytest

from src.domain.entities.chat_message import ChatMessage, MessageRole
from src.domain.entities.code_contract import (
    HIDDEN_BODY_STUB,
    FileContract,
    MethodSignature,
    TypeDefinition,
)
from src.domain.entities.doc_chunk import DocChunk
from src.domain.entities.task_node import EpisodicSummary, SubTask, TaskPlan, TaskStatus
from src.domain.exceptions.domain_exceptions import (
    CircuitOpenError,
    ContractExtractionError,
    InvalidStateTransitionError,
    SyntaxValidationError,
    TranspilationError,
)
from src.domain.value_objects.intent_type import TechStack


class TestChatMessage:
    def test_detects_persian_and_english_prompts(self) -> None:
        fa_msg = ChatMessage(role=MessageRole.USER, content="متد cancelOrder رو اضافه کن")
        en_msg = ChatMessage(role=MessageRole.USER, content="Add cancelOrder method")
        assert fa_msg.contains_persian() is True
        assert en_msg.contains_persian() is False

    def test_extracts_roo_xml_tool_calls(self) -> None:
        raw = (
            "<thinking>Need to inspect service</thinking>\n"
            "<read_file><path>app/Services/InventoryService.php</path></read_file>\n"
            "<write_to_file><path>app/Services/OrderService.php</path>"
            "<content>class OrderService {}</content></write_to_file>"
        )
        msg = ChatMessage(role=MessageRole.ASSISTANT, content=raw).with_extracted_tools()
        assert len(msg.tool_calls) == 2
        assert msg.tool_calls[0].tag_name == "read_file"
        assert msg.tool_calls[0].target_path == "app/Services/InventoryService.php"
        assert msg.tool_calls[1].tag_name == "write_to_file"
        assert msg.tool_calls[1].target_path == "app/Services/OrderService.php"

    def test_with_content_preserves_immutability(self) -> None:
        original = ChatMessage(role=MessageRole.USER, content="old content")
        updated = original.with_content("sanitized content")
        assert original.content == "old content"
        assert updated.content == "sanitized content"
        assert updated.role == MessageRole.USER

    def test_empty_content_message_handles_persian_and_tools_safely(self) -> None:
        empty = ChatMessage(role=MessageRole.USER, content="")
        assert empty.contains_persian() is False
        assert empty.extract_xml_tool_calls() == ()


class TestFileContract:
    def test_renders_black_box_contract_without_implementation_bodies(self) -> None:
        method = MethodSignature(
            name="restock",
            signature="public function restock(int $skuId, int $qty): bool",
            docblock="/** Restores SKU quantity atomically. */",
        )
        type_def = TypeDefinition(
            kind="class",
            name="InventoryService",
            docblock="/** Warehouse stock manager. */",
            fields=("public readonly string $warehouseId;",),
            methods=(method,),
        )
        contract = FileContract(
            file_path="app/Services/InventoryService.php",
            language="php",
            content_hash="abc123",
            types=(type_def,),
        )
        rendered = contract.render_black_box()
        assert "// [CONTRACT] app/Services/InventoryService.php (php)" in rendered
        assert "class InventoryService {" in rendered
        assert "public function restock(int $skuId, int $qty): bool" in rendered
        assert HIDDEN_BODY_STUB in rendered

    def test_rejects_empty_required_fields(self) -> None:
        with pytest.raises(ValueError):
            FileContract(file_path="", language="go", content_hash="123")
        with pytest.raises(ValueError):
            MethodSignature(name="", signature="func Run()")

    def test_renders_header_only_for_empty_contract(self) -> None:
        empty_contract = FileContract(file_path="empty.go", language="go", content_hash="000")
        assert empty_contract.render_black_box() == "// [CONTRACT] empty.go (go)"


class TestTaskPlanAndLifecycle:
    def test_valid_transitions_and_episodic_folding(self) -> None:
        step1 = SubTask(task_id="t1", title="Add method", description="Add cancelOrder")
        step2 = SubTask(
            task_id="t2",
            title="Add test",
            description="Write PHPUnit test",
            depends_on=("t1",),
        )
        plan = TaskPlan(plan_id="plan-1", goal="Implement cancelOrder", steps=[step1, step2])

        assert plan.next_ready_step() is step1
        step1.mark_in_progress()
        assert plan.active_step() is step1

        summary1 = EpisodicSummary(
            task_id="t1",
            summary_text="Implemented cancelOrder in OrderService.php",
            touched_files=("app/Services/OrderService.php",),
        )
        step1.mark_completed(summary1)

        assert plan.next_ready_step() is step2
        assert len(plan.completed_summaries()) == 1
        assert "OrderService.php" in summary1.render()
        assert plan.is_complete() is False

        step2.mark_in_progress()
        step2.mark_completed(EpisodicSummary(task_id="t2", summary_text="Added unit test"))
        assert plan.is_complete() is True

    def test_invalid_transition_raises_domain_error(self) -> None:
        step = SubTask(task_id="t1", title="Step 1", description="Desc")
        with pytest.raises(InvalidStateTransitionError):
            step.mark_completed(EpisodicSummary(task_id="t1", summary_text="Skipped"))

    def test_blocked_recovery_and_empty_plan_edge_cases(self) -> None:
        plan = TaskPlan(plan_id="empty", goal="Nothing yet")
        assert plan.active_step() is None
        assert plan.next_ready_step() is None
        assert plan.is_complete() is False

        step = SubTask(task_id="s1", title="Blocked step", description="Needs input")
        plan.add_step(step)
        with pytest.raises(ValueError):
            plan.add_step(SubTask(task_id="s1", title="Dup", description="Dup"))

        step.mark_blocked()
        assert step.status == TaskStatus.BLOCKED
        step.mark_in_progress()
        step.mark_completed(EpisodicSummary(task_id="s1", summary_text="Unblocked and done"))
        assert plan.is_complete() is True


class TestDocChunkAndExceptions:
    def test_doc_chunk_rerank_and_rendering(self) -> None:
        chunk = DocChunk(
            chunk_id="c1",
            content="Use DB::transaction() for atomic updates.",
            source_path="docs_corpus/laravel/transactions.md",
            stack=TechStack.LARAVEL,
            heading="Database Transactions",
            dense_score=0.62,
        )
        assert chunk.passes_threshold(0.75) is False
        reranked = chunk.with_rerank_score(0.89)
        assert reranked.passes_threshold(0.75) is True
        block = reranked.render_prompt_block()
        assert "[laravel]" in block
        assert "Database Transactions" in block

    def test_domain_exceptions_carry_structured_context(self) -> None:
        circuit_err = CircuitOpenError(fingerprint="a" * 64, repeat_count=3)
        assert circuit_err.repeat_count == 3

        syntax_err = SyntaxValidationError(
            language="go",
            file_path="main.go",
            error_message="missing '}'",
            line=42,
            column=1,
        )
        assert "line 42" in str(syntax_err)
        assert ContractExtractionError("a.go", "parse failed").file_path == "a.go"
        assert TranspilationError("سلام", "timeout").raw_prompt == "سلام"
