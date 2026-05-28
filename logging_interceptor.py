import logging
import time

import grpc


class LoggingInterceptor(grpc.ServerInterceptor):
    """Logs the lifecycle of unary-unary RPC calls."""

    def intercept_service(self, continuation, handler_call_details):
        method = handler_call_details.method
        metadata = dict(handler_call_details.invocation_metadata or [])
        start_time = time.perf_counter()

        logging.info("rpc started method=%s metadata=%s", method, metadata)

        handler = continuation(handler_call_details)
        if handler is None:
            duration_ms = (time.perf_counter() - start_time) * 1000
            logging.warning(
                "rpc handler not found method=%s duration_ms=%.2f",
                method,
                duration_ms,
            )
            return None

        if handler.unary_unary is None:
            return handler

        def logging_unary_unary(request, context):
            try:
                response = handler.unary_unary(request, context)
                duration_ms = (time.perf_counter() - start_time) * 1000
                logging.info(
                    "rpc completed method=%s status=%s duration_ms=%.2f",
                    method,
                    context.code() or grpc.StatusCode.OK,
                    duration_ms,
                )
                return response
            except Exception:
                duration_ms = (time.perf_counter() - start_time) * 1000
                logging.exception(
                    "rpc failed method=%s duration_ms=%.2f",
                    method,
                    duration_ms,
                )
                raise

        return grpc.unary_unary_rpc_method_handler(
            logging_unary_unary,
            request_deserializer=handler.request_deserializer,
            response_serializer=handler.response_serializer,
        )
