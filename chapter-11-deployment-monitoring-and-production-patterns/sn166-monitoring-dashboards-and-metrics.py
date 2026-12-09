# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Monitoring Dashboards and Metrics
# Language: python  |  source.md line 4080
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

provider = TracerProvider()
provider.add_span_processor(
    BatchSpanProcessor(OTLPSpanExporter(endpoint='http://collector:4317'))
)
