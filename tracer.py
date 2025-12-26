import logging

logger = logging.getLogger("serializer_tracer")

class SerializerDecisionTracer:
    def trace(self, request, serializer_class, reason):
        trace_data = {
            "path": request.path,
            "method": request.method,
            "serializer": serializer_class.__name__,
            "reason": reason,
            "user": str(request.user),
        }

        logger.info(f"[SERIALIZER TRACE] {trace_data}")

        # Attach to request for later use
        request.serializer_trace = trace_data
