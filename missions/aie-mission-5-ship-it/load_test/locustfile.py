"""Load test your live API. Run: locust -f load_test/locustfile.py --host https://YOUR-URL --users 50 --spawn-rate 5"""
from locust import HttpUser, task, between
import random

SAMPLES = ["payment failed for ORD-10023", "user cannot login, OTP expired", "checkout took too long", "all systems green"]

class ApiUser(HttpUser):
    wait_time = between(0.5, 2)

    @task(5)
    def predict(self):
        self.client.post("/predict", json={"text": random.choice(SAMPLES)})

    @task(1)
    def health(self):
        self.client.get("/health")
