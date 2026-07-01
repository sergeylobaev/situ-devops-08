import os
import socket

from flask import Flask
from redis import Redis
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

redis = Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True
)

VISITS = Counter("flask_visits_total", "Total visits")
HOSTNAME = os.getenv("HOSTNAME", "unknown")

@app.route("/")
def home():
    value = redis.incr("counter")
    VISITS.inc()

    return f"Visits: {value}\nPod: {HOSTNAME}\n"


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)