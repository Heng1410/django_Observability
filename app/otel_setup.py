# This imports os so we can read Docker environment variables.
import os

# This imports the main OpenTelemetry trace module.
from opentelemetry import trace

# This imports Resource so we can name this service in Jaeger.
from opentelemetry.sdk.resources import Resource

# This imports TracerProvider, which is the OpenTelemetry tracing engine.
from opentelemetry.sdk.trace import TracerProvider

# This imports BatchSpanProcessor, which sends finished spans in batches.
from opentelemetry.sdk.trace.export import BatchSpanProcessor

# This imports ConsoleSpanExporter so we can also print traces in Django logs for debugging.
from opentelemetry.sdk.trace.export import ConsoleSpanExporter

# This imports the OTLP exporter that sends traces to the OpenTelemetry Collector using gRPC.
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter

# This imports DjangoInstrumentor so Django requests are traced automatically.
from opentelemetry.instrumentation.django import DjangoInstrumentor


# This reads the service name from Docker, or uses a default name.
service_name = os.getenv("OTEL_SERVICE_NAME", "food-delivery-django")

# This reads the collector endpoint from Docker, or uses the Docker service name.
collector_endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://otel-collector:4317")


# This creates resource information that will appear in Jaeger.
resource = Resource.create(
    # This creates OpenTelemetry resource attributes.
    {
        # This names the service in Jaeger.
        "service.name": service_name,
    }
)


# This creates the tracing engine and attaches the service name.
provider = TracerProvider(resource=resource)

# This creates an exporter that sends traces to the OpenTelemetry Collector.
otlp_exporter = OTLPSpanExporter(
    # This tells the exporter where the collector is.
    endpoint=collector_endpoint,

    # This disables TLS because this is local Docker traffic.
    insecure=True,
)

# This sends finished spans to the OpenTelemetry Collector.
provider.add_span_processor(BatchSpanProcessor(otlp_exporter))

# This also prints finished spans to Django logs so we can verify traces locally.
provider.add_span_processor(BatchSpanProcessor(ConsoleSpanExporter()))

# This makes our tracing engine the global OpenTelemetry provider.
trace.set_tracer_provider(provider)

# This automatically instruments Django requests.
DjangoInstrumentor().instrument()