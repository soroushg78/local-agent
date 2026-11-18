"""Deterministic token budget value object for KV-Cache-aligned prompt compilation."""

from __future__ import annotations

from dataclasses import dataclass

from src.domain.exceptions.domain_exceptions import TokenBudgetExceededError


@dataclass(frozen=True, slots=True)
class TokenBudget:
    """Immutable token allocation rules across the 5 KV-aligned prompt blocks (Section 5.3).

    Blocks are strictly ordered from most static (highest VRAM cache reuse) to most dynamic:
      1. System instructions & Roo Code XML tool schemas
      2. Black-Box Dependency API Contracts (FalkorDB 1-Hop)
      3. Top-3 Hybrid RAG documentation chunks (Qdrant + Infinity Reranker)
      4. Episodic memory summaries + active subtask directive
      5. Sanitized active turn history + transpiled user prompt + circuit breaker alerts
    """

    total_context: int
    output_reserve: int
    block1_system_cap: int
    block2_contracts_cap: int
    block3_rag_cap: int
    block4_episodic_cap: int
    block5_history_cap: int

    def __post_init__(self) -> None:
        fields = (
            ("total_context", self.total_context),
            ("output_reserve", self.output_reserve),
            ("block1_system_cap", self.block1_system_cap),
            ("block2_contracts_cap", self.block2_contracts_cap),
            ("block3_rag_cap", self.block3_rag_cap),
            ("block4_episodic_cap", self.block4_episodic_cap),
            ("block5_history_cap", self.block5_history_cap),
        )
        for name, value in fields:
            if value <= 0:
                raise ValueError(f"{name} must be strictly positive, got {value}.")

        allocated = self.allocated_input_tokens + self.output_reserve
        if allocated > self.total_context:
            raise TokenBudgetExceededError(
                f"Configured block caps + output_reserve ({allocated}) exceed "
                f"total_context ({self.total_context}).",
                used_tokens=allocated,
                max_tokens=self.total_context,
                block_name="configuration",
            )

    @property
    def max_input_tokens(self) -> int:
        """Maximum tokens available for all 5 input blocks combined."""
        return self.total_context - self.output_reserve

    @property
    def allocated_input_tokens(self) -> int:
        """Sum of the 5 configured input block caps."""
        return (
            self.block1_system_cap
            + self.block2_contracts_cap
            + self.block3_rag_cap
            + self.block4_episodic_cap
            + self.block5_history_cap
        )

    def remaining_history_tokens(self, used_blocks_1_to_4: int) -> int:
        """Calculates available tokens for Block 5 given actual usage of Blocks 1-4."""
        if used_blocks_1_to_4 < 0:
            raise ValueError("used_blocks_1_to_4 must be non-negative.")
        return max(0, self.max_input_tokens - used_blocks_1_to_4)

    def validate_usage(
        self,
        *,
        block1: int,
        block2: int,
        block3: int,
        block4: int,
        block5: int,
    ) -> None:
        """Validates actual measured token counts against total input capacity."""
        total_used = block1 + block2 + block3 + block4 + block5
        if total_used > self.max_input_tokens:
            raise TokenBudgetExceededError(
                f"Compiled prompt uses {total_used} tokens, exceeding max input "
                f"budget of {self.max_input_tokens} tokens.",
                used_tokens=total_used,
                max_tokens=self.max_input_tokens,
                block_name="compiled_prompt",
            )

    @classmethod
    def default_12k(cls) -> TokenBudget:
        """Exact 12,288-token budget specified in ARCHITECTURE.md Section 5.3 (IQ4_XS)."""
        return cls(
            total_context=12288,
            output_reserve=3072,
            block1_system_cap=2200,
            block2_contracts_cap=1800,
            block3_rag_cap=1500,
            block4_episodic_cap=800,
            block5_history_cap=2916,
        )

    @classmethod
    def default_8k(cls) -> TokenBudget:
        """Balanced 8,192-token budget for Q4_K_M on RTX 3050 6GB (5.10 GB WSL2 cap)."""
        return cls(
            total_context=8192,
            output_reserve=2048,
            block1_system_cap=1500,
            block2_contracts_cap=1200,
            block3_rag_cap=1000,
            block4_episodic_cap=544,
            block5_history_cap=1900,
        )

    @classmethod
    def for_context_window(cls, context_size: int) -> TokenBudget:
        """Returns an appropriate TokenBudget for common or custom context sizes."""
        if context_size == 12288:
            return cls.default_12k()
        if context_size == 8192:
            return cls.default_8k()
        if context_size < 2048:
            raise ValueError(f"context_size must be at least 2048, got {context_size}.")

        output_reserve = context_size // 4
        input_total = context_size - output_reserve
        b1 = int(input_total * 0.24)
        b2 = int(input_total * 0.19)
        b3 = int(input_total * 0.16)
        b4 = int(input_total * 0.09)
        b5 = input_total - (b1 + b2 + b3 + b4)
        return cls(
            total_context=context_size,
            output_reserve=output_reserve,
            block1_system_cap=b1,
            block2_contracts_cap=b2,
            block3_rag_cap=b3,
            block4_episodic_cap=b4,
            block5_history_cap=b5,
        )
