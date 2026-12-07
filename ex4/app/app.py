import os
from flask import Flask
import redis

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "localhost")
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)

@app.route("/")
def index():
    visites = r.incr("visites")
    return f"Nombre de visites : {visites}\n"
