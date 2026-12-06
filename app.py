from flask import Flask
import redis

app = Flask(__name__)
# Connect to the Redis container using the hostname 'redis'
cache = redis.Redis(host='redis', port=6379)

@app.route('/')
def hello():
    try:
        # Increment the visit count in Redis
        count = cache.incr('hits')
        return f"<h1>Hello from Dockerized Flask!</h1><p>This page has been viewed <b>{count}</b> times.</p>"
    except Exception as e:
        return f"<h1>Error connecting to Redis</h1><p>{e}</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)