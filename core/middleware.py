import time

class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()
        print(f"Request: {request.method} {request.path}")
        response = self.get_response(request)
        duration = time.time() - start_time
        print(f"Completed in {duration:.2f}s")
        return response