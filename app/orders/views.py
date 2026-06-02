# This imports JsonResponse so Django can return JSON data.
from django.http import JsonResponse

# This imports csrf_exempt so Postman/curl can send POST requests without CSRF errors.
from django.views.decorators.csrf import csrf_exempt

# This imports the Order model so we can create orders in the database.
from .models import Order

# This imports our Prometheus counter and histogram metrics.
from .metrics import orders_counter, payment_histogram

# This imports Python logging so we can write structured logs.
import logging

# This imports time so we can simulate slow payment processing.
import time


# This creates a logger named "orders".
logger = logging.getLogger("orders")


# This disables CSRF protection for this API endpoint.
@csrf_exempt
def create_order(request):
    # This defines the create_order API view.

    if request.method != "POST":
        # This checks if the request is not POST.

        logger.info(
            # This writes a structured log.
            "invalid_request_method",
            # This is the log message.
            extra={
                # This adds extra JSON fields to the log.
                "method": request.method,
                # This stores the request method.
                "path": request.path,
                # This stores the request path.
            },
            # This closes the extra log data.
        )
        # This closes the logger call.

        return JsonResponse(
            # This returns a JSON response.
            {"error": "Only POST requests are allowed"},
            # This is the JSON body.
            status=405,
            # This sets HTTP status 405 Method Not Allowed.
        )
        # This closes the JsonResponse.

    logger.info(
        # This writes a structured log.
        "order_request_started",
        # This is the log message.
        extra={
            # This adds extra JSON fields to the log.
            "method": request.method,
            # This stores the request method.
            "path": request.path,
            # This stores the request path.
        },
        # This closes the extra log data.
    )
    # This closes the logger call.

    orders_counter.inc()
    # This increases the Prometheus order counter by 1.

    slow_payment = request.GET.get("slow") == "true"
    # This checks if the URL has ?slow=true.

    payment_sleep_seconds = 5 if slow_payment else 1
    # This uses 5 seconds for slow payments and 1 second for normal payments.

    order = Order.objects.create(
        # This creates a new order in the database.
        customer_name="John Doe",
        # This stores the customer name.
        item="Pizza Margherita",
        # This stores the item name.
        price=12.99,
        # This stores the item price.
    )
    # This closes the order creation.

    logger.info(
        # This writes a structured log.
        "order_created",
        # This is the log message.
        extra={
            # This adds extra JSON fields to the log.
            "order_id": order.id,
            # This stores the order ID.
            "customer_name": order.customer_name,
            # This stores the customer name.
            "item": order.item,
            # This stores the item name.
            "price": str(order.price),
            # This stores the price as text for JSON logging.
            "slow_payment": slow_payment,
            # This stores whether this request is slow.
        },
        # This closes the extra log data.
    )
    # This closes the logger call.

    logger.info(
        # This writes a structured log.
        "payment_started",
        # This is the log message.
        extra={
            # This adds extra JSON fields to the log.
            "order_id": order.id,
            # This stores the order ID.
            "sleep_seconds": payment_sleep_seconds,
            # This stores the simulated payment delay.
        },
        # This closes the extra log data.
    )
    # This closes the logger call.

    with payment_histogram.time():
        # This measures how long the payment simulation takes.

        time.sleep(payment_sleep_seconds)
        # This simulates the payment processor taking time.

    logger.info(
        # This writes a structured log.
        "payment_success",
        # This is the log message.
        extra={
            # This adds extra JSON fields to the log.
            "order_id": order.id,
            # This stores the order ID.
            "payment_status": "success",
            # This stores the payment result.
            "payment_duration_seconds": payment_sleep_seconds,
            # This stores how long the simulated payment took.
            "slow_payment": slow_payment,
            # This stores whether this was a slow payment.
        },
        # This closes the extra log data.
    )
    # This closes the logger call.

    return JsonResponse(
        # This returns a JSON response.
        {"status": "success", "order_id": order.id},
        # This is the JSON body.
    )
    # This closes the JsonResponse.