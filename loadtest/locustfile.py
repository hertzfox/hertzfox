from locust import HttpUser, between, task


class Visitor(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.client.headers['Host'] = 'hertzfox.com'

    @task(3)
    def home(self):
        self.client.get('/')

    @task(1)
    def health(self):
        self.client.get('/health/')

    @task(1)
    def static_file(self):
        self.client.get('/static/admin/css/base.css')