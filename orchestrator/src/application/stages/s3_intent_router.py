"""Stage 3: Semantic Intent Router and Tech Stack Detector Stage."""

from __future__ import annotations

import re

from src.domain.entities.chat_message import MessageRole
from src.domain.value_objects.intent_type import IntentType, TechStack
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage

_PATH_TAG_RE = re.compile(r"<path>\s*(.*?)\s*</path>", re.DOTALL | re.IGNORECASE)
_FILE_PATH_RE = re.compile(
    r"\b([a-zA-Z0-9_\-./\\]+\.(?:blade\.php|go|php|tsx|jsx|ts|mjs|cjs|js|py|pyi|sh|bash|conf|json|yaml|yml|html|css|sql)|(?:[a-zA-Z0-9_\-./\\]+/)?Dockerfile(?:\.[a-zA-Z0-9_\-]+)?|(?:\.htaccess))(?::\d+)*\b",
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
    "multi-step", "dag", "pipeline", "workflow", "architecture",
    "full system", "entire system", "from scratch", "scaffold",
    "entire project", "full project", "end-to-end", "plan and implement", "milestone",
)
_EDIT_KEYWORDS = (
    "fix", "edit", "modify", "update", "patch", "refactor", "replace",
    "add", "change", "remove", "implement", "bug", "error", "nil pointer", "exception",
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
                candidates.append(re.sub(r":\d+(?::\d+)?$", "", path))
        for msg in context.messages:
            for match in _PATH_TAG_RE.finditer(msg.content):
                candidates.append(match.group(1).strip())
            for tc in msg.tool_calls:
                if tc.target_path:
                    candidates.append(tc.target_path.strip())
        return list(dict.fromkeys(c for c in candidates if c))

    def _append_unique(self, detected: list[TechStack], *stacks: TechStack) -> None:
        for stack in stacks:
            if stack != TechStack.UNKNOWN and stack not in detected:
                detected.append(stack)

    def _detect_stacks(self, target_files: list[str], prompt_lower: str) -> list[TechStack]:
        detected: list[TechStack] = []
        for file_path in target_files:
            lower = file_path.lower()
            if lower.endswith("dockerfile") or ".dockerfile" in lower or lower.endswith(".htaccess") or lower.endswith(".conf"):
                self._append_unique(detected, TechStack.DEVOPS)
                continue
            ext = "blade.php" if lower.endswith(".blade.php") else (lower.rsplit(".", 1)[1] if "." in lower else "")
            stack = TechStack.from_extension(ext)
            self._append_unique(detected, stack)
            if ext in ("php", "blade.php"):
                self._append_unique(detected, TechStack.PHP)
            elif ext in ("tsx", "jsx"):
                self._append_unique(detected, TechStack.TYPESCRIPT, TechStack.JAVASCRIPT)
            elif ext in ("ts", "mts", "cts"):
                self._append_unique(detected, TechStack.JAVASCRIPT)
            elif ext == "sql":
                self._append_unique(detected, TechStack.MYSQL, TechStack.SQLITE)

        keyword_maps: tuple[tuple[str, tuple[TechStack, ...]], ...] = (
            (r"\b(?:golang|goroutines?|channels?)\b|\bgo\b", (TechStack.GOLANG,)),
            (r"\b(?:laravel|eloquent|artisan|blade)\b", (TechStack.LARAVEL, TechStack.PHP)),
            (r"\bphp\b", (TechStack.PHP, TechStack.LARAVEL)),
            (r"\binertia\b", (TechStack.INERTIA, TechStack.REACT, TechStack.JAVASCRIPT)),
            (r"\breact\b", (TechStack.REACT, TechStack.JAVASCRIPT)),
            (r"\btypescript\b", (TechStack.TYPESCRIPT, TechStack.JAVASCRIPT)),
            (r"\b(?:javascript|ecmascript|es202\d|es6|nodejs)\b|\bjs\b", (TechStack.JAVASCRIPT,)),
            (r"\b(?:tailwind|tailwindcss|css|flexbox|grid-cols|dark:)\b", (TechStack.TAILWIND,)),
            (
                r"\b(?:python|fastapi|pydantic|pandas|polars|numpy|plotly|seaborn|sklearn|scikit-learn|sqlalchemy|duckdb|pytorch|torch|cuda|autograd|qdrant|redis|falkordb|httpx|asyncio|uvicorn|pytest)\b",
                (TechStack.PYTHON,),
            ),
            (r"\b(?:mongodb|mongo|mongosh|bson|objectid)\b", (TechStack.MONGODB,)),
            (r"\b(?:postgresql|postgres|psql|pgvector|jsonb|plpgsql)\b", (TechStack.POSTGRESQL,)),
            (r"\b(?:mysql|innodb|mysqldump|mariadb)\b", (TechStack.MYSQL,)),
            (r"\b(?:sqlite|sqlite3|fts5|pragma)\b", (TechStack.SQLITE,)),
            (
                r"\b(?:docker|dockerfile|docker-compose|compose\.ya?ml|container|nginx|apache|httpd|htaccess|virtualhost|mod_rewrite|mod_proxy|bash|shell|linux|systemd|systemctl|chmod|chown|cron|crontab|ufw|iptables|ssh|reverse\s+proxy|certbot)\b",
                (TechStack.DEVOPS,),
            ),
        )
        for pattern, stacks in keyword_maps:
            if re.search(pattern, prompt_lower):
                self._append_unique(detected, *stacks)

        if not any(s in detected for s in (TechStack.POSTGRESQL, TechStack.MYSQL, TechStack.SQLITE, TechStack.MONGODB)):
            if re.search(r"\b(?:sql|select\s+.+\s+from|inner\s+join|left\s+join|group\s+by|database\s+query)\b", prompt_lower):
                self._append_unique(detected, TechStack.POSTGRESQL, TechStack.MYSQL, TechStack.SQLITE)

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
