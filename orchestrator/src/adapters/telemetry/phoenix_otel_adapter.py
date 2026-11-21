"""Arize Phoenix OpenTelemetry Sink Adapter for trace and span exports."""

from __future__ import annotations

from collections.abc import Mapping
import logging
from typing import Any

from src.ports.outbound.telemetry_port import ITelemetrySink, TelemetryEvent

logger = logging.getLogger("symphonic.telemetry.phoenix")

# Optional OpenTelemetry imports with graceful fallback
try:
    from opentelemetry import trace
    from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import (  # type: ignore[import-not-found]
        OTLPSpanExporter,
    )
    from opentelemetry.sdk.resources import Resource  # type: ignore[import-not-found]
    from opentelemetry.sdk.trace import TracerProvider  # type: ignore[import-not-found]
    from opentelemetry.sdk.trace.export import (  # type: ignore[import-not-found]
        BatchSpanProcessor,
    )

    HAS_OTEL = True
except ImportError:
    HAS_OTEL = False
    TracerProvider = None


class PhoenixOtelAdapter(ITelemetrySink):
    """Outbound telemetry adapter exporting pipeline execution traces to Arize Phoenix."""

    def __init__(
        self,
        endpoint: str = "http://phoenix:4317",
        service_name: str = "symphonic-orchestrator",
        enabled: bool = True,
    ) -> None:
        self._endpoint = endpoint
        self._service_name = service_name
        self._enabled = enabled and HAS_OTEL
        self._tracer_provider: Any = None
        self._tracer: Any = None

        if self._enabled:
            self._init_tracer()
        elif not HAS_OTEL:
            logger.info("OpenTelemetry SDK not detected; Phoenix telemetry adapter in mock mode.")

    def _init_tracer(self) -> None:
        """Initializes the OTel TracerProvider with OTLP gRPC exporter."""
        try:
            resource = Resource.create({"service.name": self._service_name})
            provider = TracerProvider(resource=resource)
            exporter = OTLPSpanExporter(endpoint=self._endpoint, insecure=True)
            processor = BatchSpanProcessor(exporter)
            provider.add_span_processor(processor)
            self._tracer_provider = provider
            self._tracer = provider.get_tracer("symphonic.pipeline")
            logger.info("Phoenix OTel Tracer initialized -> %s", self._endpoint)
        except Exception as exc:
            logger.warning("Failed to initialize Phoenix OTel exporter: %s", exc)
            self._enabled = False

    async def emit(self, event: TelemetryEvent) -> None:
        """Translates a TelemetryEvent into an OpenTelemetry span with structured attributes."""
        if not self._enabled or self._tracer is None:
            return

        span_name = f"stage.{event.stage_name}"
        try:
            with self._tracer.start_as_current_span(span_name) as span:
                span.set_attribute("symphonic.session_id", event.session_id)
                span.set_attribute("symphonic.stage_name", event.stage_name)
                span.set_attribute("symphonic.event_type", event.event_type)
                span.set_attribute("symphonic.timestamp", event.timestamp.isoformat())

                for key, val in event.payload.items():
                    attr_key = f"symphonic.{key}"
                    if isinstance(val, (str, bool, int, float)):
                        span.set_attribute(attr_key, val)
                    elif isinstance(val, Mapping):
                        span.set_attribute(attr_key, str(dict(val)))
        except Exception as exc:
            logger.debug("Failed emitting OTel span for %s: %s", event.event_type, exc)

    async def flush(self) -> None:
        """Flushes buffered OTel spans before shutdown."""
        if self._tracer_provider is not None:
            try:
                self._tracer_provider.force_flush(timeout_millis=2000)
            except Exception as exc:
                logger.debug("OTel flush completed with exception: %s", exc)
