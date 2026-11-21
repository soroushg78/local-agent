"""Stage 5: Black-Box Dependency Contract Harvester Stage."""

from __future__ import annotations

import logging
from collections.abc import Sequence

from src.domain.entities.code_contract import FileContract
from src.ports.inbound.pipeline_stage_port import ContextT, IPipelineStage
from src.ports.outbound.graph_store_port import IGraphStore
from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent

logger = logging.getLogger(__name__)


def _normalize_path(path: str) -> str:
    """Normalizes file paths into forward-slash relative paths for uniform comparison."""
    p = path.strip().replace("\\", "/").rstrip("/")
    while p.startswith("./"):
        p = p[2:]
    return p


def _is_target_file(dep_path: str, normalized_targets: set[str]) -> bool:
    """Checks if a dependency path matches any active target file."""
    norm = _normalize_path(dep_path).lower()
    if norm in normalized_targets:
        return True
    for target in normalized_targets:
        if not target:
            continue
        if norm.endswith("/" + target) or target.endswith("/" + norm):
            return True
    return False


class BlackBoxContractHarvesterStage(IPipelineStage):
    """Stage 5: Black-Box Contract Harvester Stage.

    Queries FalkorDB for 1-hop dependency contracts of target files, excludes target files,
    deduplicates contracts, and injects them into context.dependency_contracts.
    """

    def __init__(
        self,
        graph_store: IGraphStore,
        telemetry_sink: ITelemetrySink | None = None,
    ) -> None:
        self._graph_store = graph_store
        self._telemetry_sink = telemetry_sink
        self._harvested_count: int = 0

    @property
    def stage_name(self) -> str:
        """Human-readable identifier of this pipeline stage."""
        return "Stage 5: BlackBoxContractHarvester"

    @property
    def harvested_count(self) -> int:
        """Returns the number of dependency contracts harvested in the last run."""
        return self._harvested_count

    async def execute(self, context: ContextT) -> ContextT:
        """Enriches context with 1-hop black-box contracts for all target files."""
        if not context.target_files:
            context.dependency_contracts = []
            self._harvested_count = 0
            return context

        norm_targets: set[str] = {
            _normalize_path(t).lower() for t in context.target_files if t.strip()
        }
        harvested: list[FileContract] = []
        seen_paths: set[str] = set()

        for target in context.target_files:
            target_clean = target.strip()
            if not target_clean:
                continue

            try:
                deps = await self._graph_store.get_one_hop_dependencies(target_clean)
                norm_target = _normalize_path(target_clean)
                if not deps and norm_target != target_clean:
                    deps = await self._graph_store.get_one_hop_dependencies(norm_target)
                if not deps and norm_target.lower() != norm_target:
                    deps = await self._graph_store.get_one_hop_dependencies(norm_target.lower())
            except Exception as exc:
                logger.warning(
                    "Failed to query 1-hop dependencies for target '%s': %s",
                    target_clean,
                    exc,
                )
                continue

            for dep in deps:
                norm_dep = _normalize_path(dep.file_path).lower()
                if _is_target_file(norm_dep, norm_targets):
                    continue
                if norm_dep in seen_paths:
                    continue
                seen_paths.add(norm_dep)
                harvested.append(dep)

        context.dependency_contracts = harvested
        self._harvested_count = len(harvested)

        if self._telemetry_sink is not None:
            try:
                await self._telemetry_sink.emit(
                    TelemetryEvent(
                        event_type="stage_end",
                        session_id=context.session_id,
                        stage_name=self.stage_name,
                        payload={
                            "contracts_count": self._harvested_count,
                            "target_files": list(context.target_files),
                            "harvested_files": [c.file_path for c in harvested],
                        },
                    )
                )
            except Exception as exc:
                logger.warning("Telemetry emission failed in Stage 5: %s", exc)

        return context
