"""Stage 3: Semantic Intent Router and Tech Stack Detector Stage."""

from __future__ import annotations

import re

from src.domain.entities.chat_message import MessageRole
from src.domain.value_objects.intent_type import IntentType, TechStack
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage

_PATH_TAG_RE = re.compile(r"<path>\s*(.*?)\s*</path>", re.DOTALL | re.IGNORECASE)
_FILE_PATH_RE = re.compile(
    r"\b([a-zA-Z0-9_\-./\\]+\.(?:blade\.php|go|php|tsx|jsx|ts|js|py|json|yaml|yml|html|css|sql))(?::\d+)*\b",
    re.IGNORECASE,
)
_TOOL_RESULT_PREFIXES = (
    "<read_file_result",
    "<execute_command_result",
    "<apply_diff_result",
    "<write_to_file_result",
    "<tool_result",
)
_COMPLEX_DAG_KEYWORDS = (
    "multi-step",
    "dag",
    "pipeline",
    "workflow",
    "architecture",
    "full system",
    "entire system",
    "from scratch",
    "scaffold",
    "entire project",
    "full project",
    "end-to-end",
    "plan and implement",
    "milestone",
)
_EDIT_KEYWORDS = (
    "fix",
    "edit",
    "modify",
    "update",
    "patch",
    "refactor",
    "replace",
    "add",
    "change",
    "remove",
    "implement",
    "bug",
    "error",
    "nil pointer",
    "exception",
)
_QUERY_PREFIXES = ("what", "explain", "how", "why", "describe", "who", "where", "can you", "could you", "tell me")


class SemanticIntentRouterStage(IPipelineStage):
    """Classifies user intent, identifies referenced files, and detects active tech stacks."""

    @property
    def stage_name(self) -> str:
        return "Stage 3: SemanticIntentRouterStage"

    def _extract_target_files(self, prompt: str, context: ContextT) -> list[str]:
        candidates: list[str] = []
        for match in _PATH_TAG_RE.finditer(prompt):
            candidates.append(match.group(1).strip())

        for match in _FILE_PATH_RE.finditer(prompt):
            path = match.group(1).strip()
            if not path.startswith(("http://", "https://")):
                clean_path = re.sub(r":\d+(?::\d+)?$", "", path)
                candidates.append(clean_path)

        for msg in context.messages:
            for match in _PATH_TAG_RE.finditer(msg.content):
                candidates.append(match.group(1).strip())
            for tc in msg.tool_calls:
                if tc.target_path:
                    candidates.append(tc.target_path.strip())

        seen: set[str] = set()
        deduped: list[str] = []
        for c in candidates:
            if c and c not in seen:
                seen.add(c)
                deduped.append(c)
        return deduped

    def _detect_stacks(self, target_files: list[str], prompt_lower: str) -> list[TechStack]:
        detected: list[TechStack] = []
        for file_path in target_files:
            lower = file_path.lower()
            if lower.endswith(".blade.php"):
                ext = "blade.php"
            elif "." in lower:
                ext = lower.rsplit(".", 1)[1]
            else:
                ext = ""
            stack = TechStack.from_extension(ext)
            if stack != TechStack.UNKNOWN and stack not in detected:
                detected.append(stack)
            if ext in ("tsx", "jsx") and TechStack.TYPESCRIPT not in detected:
                detected.append(TechStack.TYPESCRIPT)

        keyword_maps: tuple[tuple[str, TechStack], ...] = (
            ("golang", TechStack.GOLANG),
            (r"\bgo\b", TechStack.GOLANG),
            ("laravel", TechStack.LARAVEL),
            (r"\bphp\b", TechStack.LARAVEL),
            ("react", TechStack.REACT),
            ("typescript", TechStack.TYPESCRIPT),
            ("inertia", TechStack.INERTIA),
        )
        for pattern, stack in keyword_maps:
            if re.search(pattern, prompt_lower) and stack not in detected:
                detected.append(stack)

        return detected if detected else [TechStack.UNKNOWN]

    def _classify_intent(self, prompt: str, target_files: list[str], context: ContextT) -> IntentType:
        if context.messages:
            last_msg = context.messages[-1]
            if last_msg.role == MessageRole.TOOL:
                return IntentType.TOOL_FEEDBACK
            if any(prefix in last_msg.content for prefix in _TOOL_RESULT_PREFIXES):
                return IntentType.TOOL_FEEDBACK

        prompt_lower = prompt.lower().strip()
        has_edit_keyword = any(re.search(rf"\b{kw}\b", prompt_lower) for kw in _EDIT_KEYWORDS)
        is_query_phrase = any(prompt_lower.startswith(q) for q in _QUERY_PREFIXES)

        if is_query_phrase and not has_edit_keyword:
            return IntentType.CHAT_QUERY

        if any(kw in prompt_lower for kw in _COMPLEX_DAG_KEYWORDS):
            return IntentType.COMPLEX_DAG

        if has_edit_keyword or (target_files and not is_query_phrase):
            return IntentType.DIRECT_EDIT

        return IntentType.CHAT_QUERY

    async def execute(self, context: ContextT) -> ContextT:
        """Enriches context with classified intent, target files, and active stacks."""
        prompt = context.transpiled_prompt or context.raw_user_prompt or ""
        target_files = self._extract_target_files(prompt, context)
        active_stacks = self._detect_stacks(target_files, prompt.lower())
        intent = self._classify_intent(prompt, target_files, context)

        context.intent = intent
        context.target_files = target_files
        context.active_stacks = active_stacks
        return context
