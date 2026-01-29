from locust import HttpUser, task

class EventsUser(HttpUser):
    host = "http://localhost:8000"
    wait_time = lambda self: 1

    @task
    def view_events(self):
        self.client.get("/events")
