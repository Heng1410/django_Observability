# orders/metrics.py
from prometheus_client import Counter, Histogram

# Total number of orders placed
orders_counter = Counter(
    'orders_total',              # metric name
    'Total number of orders'     # description
)

# Histogram to measure payment duration
payment_histogram = Histogram(
    'payment_duration_seconds',  # metric name
    'Duration of payment simulation in seconds'  # description
)