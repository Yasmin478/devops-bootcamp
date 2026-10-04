from flask import Flask, Response, request
import requests
import time
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

QUOTE_API = "https://zenquotes.io/api/random"

REQUEST_COUNT = Counter(
    "flask_http_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"],
)

REQUEST_LATENCY = Histogram(
    "flask_http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["method", "endpoint"],
)


@app.before_request
def start_timer():
    request._start_time = time.perf_counter()


@app.after_request
def record_metrics(response):
    duration = time.perf_counter() - request._start_time

    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.endpoint or "unknown",
        status=response.status_code,
    ).inc()

    REQUEST_LATENCY.labels(
        method=request.method,
        endpoint=request.endpoint or "unknown",
    ).observe(duration)

    return response


@app.route("/")
def home():
    return {
        "message": "Quote API is running",
        "routes": [
            "/random",
            "/health",
            "/metrics",
        ],
    }


@app.route("/random")
def random_quote():
    try:
        response = requests.get(QUOTE_API, timeout=15)

        if response.status_code != 200:
            return {
                "error": "Failed to fetch quote"
            }, 500

        data = response.json()[0]

        return {
            "quote": data["q"],
            "author": data["a"]
        }

    except requests.exceptions.RequestException:
        return {
            "error": "Quote service unavailable"
        }, 500


@app.route("/health")
def health():
    return {
        "status": "healthy and running"
    }


@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)