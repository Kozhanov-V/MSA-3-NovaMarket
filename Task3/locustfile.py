from locust import HttpUser, between, task

class ScaleTestUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task
    def index(self):
        self.client.get("/")
