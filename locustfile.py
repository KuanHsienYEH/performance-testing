from locust import HttpUser, task, between


class ApplicationUser(HttpUser):

    wait_time = between(1, 3)

    # @task(3)
    # def data_processing(self):
    #     self.client.get("/data-processing", name="Data Processing")

    # @task(3)
    # def database_query(self):
    #     self.client.get("/database-query", name="Database Query")

    # @task(3)
    # def api_request(self):
    #     self.client.get("/api-request", name="External API Request")

    # @task(3)
    # def file_io(self):
    #     self.client.get("/file-io", name="File I/O")

    # @task(3)
    # def computation(self):
    #     self.client.get("/computation", name="Computation")

    @task(3)
    def logging(self):
        self.client.get("/logging", name="Logging")