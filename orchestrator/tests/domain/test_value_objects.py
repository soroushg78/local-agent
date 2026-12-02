"""Unit tests for Domain Value Objects (TokenBudget, ActionFingerprint, IntentType, TechStack)."""

from __future__ import annotations

import pytest

from src.domain.exceptions.domain_exceptions import TokenBudgetExceededError
from src.domain.value_objects.action_fingerprint import ActionFingerprint
from src.domain.value_objects.intent_type import IntentType, TechStack
from src.domain.value_objects.token_budget import TokenBudget


class TestTokenBudget:
    def test_default_12k_matches_architecture_spec(self) -> None:
        budget = TokenBudget.default_12k()
        assert budget.total_context == 12288
        assert budget.output_reserve == 3072
        assert budget.max_input_tokens == 9216
        assert budget.allocated_input_tokens == 9216
        assert budget.block1_system_cap == 2200
        assert budget.block2_contracts_cap == 1800
        assert budget.block3_rag_cap == 1500
        assert budget.block4_episodic_cap == 800
        assert budget.block5_history_cap == 2916

    def test_default_8k_fits_within_context_window(self) -> None:
        budget = TokenBudget.default_8k()
        assert budget.total_context == 8192
        assert budget.output_reserve == 2048
        assert budget.max_input_tokens == 6144
        assert budget.allocated_input_tokens == 6144

    def test_for_context_window_factory(self) -> None:
        assert TokenBudget.for_context_window(12288) == TokenBudget.default_12k()
        assert TokenBudget.for_context_window(8192) == TokenBudget.default_8k()
        custom = TokenBudget.for_context_window(16384)
        assert custom.total_context == 16384
        assert custom.allocated_input_tokens + custom.output_reserve == 16384

    def test_rejects_over_allocated_budget(self) -> None:
        with pytest.raises(TokenBudgetExceededError) as exc_info:
            TokenBudget(
                total_context=4096,
                output_reserve=1024,
                block1_system_cap=1000,
                block2_contracts_cap=1000,
                block3_rag_cap=1000,
                block4_episodic_cap=500,
                block5_history_cap=500,
            )
        assert exc_info.value.used_tokens == 5024
        assert exc_info.value.max_tokens == 4096

    def test_rejects_non_positive_values(self) -> None:
        with pytest.raises(ValueError):
            TokenBudget.for_context_window(1024)

    def test_remaining_history_and_validate_usage(self) -> None:
        budget = TokenBudget.default_8k()
        assert budget.remaining_history_tokens(0) == budget.max_input_tokens
        assert budget.remaining_history_tokens(3000) == 3144
        assert budget.remaining_history_tokens(9999) == 0

        budget.validate_usage(block1=1000, block2=800, block3=600, block4=200, block5=1500)
        with pytest.raises(TokenBudgetExceededError):
            budget.validate_usage(block1=2000, block2=2000, block3=2000, block4=500, block5=500)


class TestActionFingerprint:
    def test_deterministic_and_normalizes_whitespace_and_paths(self) -> None:
        fp1 = ActionFingerprint.from_action(
            tool_name="Write_To_File",
            target_file=r"app\Services\OrderService.php",
            raw_content="function cancel() {\n   return true;\n}",
        )
        fp2 = ActionFingerprint.from_action(
            tool_name="write_to_file ",
            target_file="app/services/orderservice.php",
            raw_content="function cancel() { return true; }",
        )
        assert fp1 == fp2
        assert len(fp1.digest) == 64
        assert len(fp1.short(12)) == 12

    def test_different_content_produces_different_digest(self) -> None:
        fp1 = ActionFingerprint.from_action(
            tool_name="apply_diff",
            target_file="main.go",
            raw_content="return nil",
        )
        fp2 = ActionFingerprint.from_action(
            tool_name="apply_diff",
            target_file="main.go",
            raw_content="return err",
        )
        assert fp1.digest != fp2.digest

    def test_rejects_invalid_digest_or_empty_tool(self) -> None:
        with pytest.raises(ValueError):
            ActionFingerprint(digest="not-a-sha256", tool_name="read_file", target_file="a.go")
        with pytest.raises(ValueError):
            ActionFingerprint.from_action(tool_name="   ", target_file="a.go", raw_content="x")

    def test_handles_empty_target_file(self) -> None:
        fp = ActionFingerprint.from_action(
            tool_name="execute_command",
            target_file="",
            raw_content="go test ./...",
        )
        assert fp.target_file == ""
        assert len(fp.digest) == 64


class TestIntentAndStack:
    def test_intent_values(self) -> None:
        assert IntentType.DIRECT_EDIT.value == "DIRECT_EDIT"
        assert IntentType.COMPLEX_DAG.value == "COMPLEX_DAG"
        assert IntentType.TOOL_FEEDBACK.value == "TOOL_FEEDBACK"

    def test_tech_stack_from_extension(self) -> None:
        assert TechStack.from_extension(".go") == TechStack.GOLANG
        assert TechStack.from_extension("php") == TechStack.LARAVEL
        assert TechStack.from_extension(".tsx") == TechStack.REACT
        assert TechStack.from_extension(".ts") == TechStack.TYPESCRIPT
        assert TechStack.from_extension(".js") == TechStack.JAVASCRIPT
        assert TechStack.from_extension(".py") == TechStack.PYTHON
        assert TechStack.from_extension(".sql") == TechStack.POSTGRESQL
        assert TechStack.from_extension(".sqlite3") == TechStack.SQLITE
        assert TechStack.from_extension(".rs") == TechStack.UNKNOWN
