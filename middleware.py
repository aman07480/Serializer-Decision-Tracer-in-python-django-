class SerializerTraceMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        trace = getattr(request, "serializer_trace", None)
        if trace:
            response["X-Serializer-Used"] = trace["serializer"]
            response["X-Serializer-Reason"] = trace["reason"]

        return response
