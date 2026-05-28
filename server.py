import logging
import sys
from concurrent import futures
from pathlib import Path

import grpc

from logging_interceptor import LoggingInterceptor

sys.path.insert(0, str(Path(__file__).resolve().parent / "proto"))
import logs_pb2
import logs_pb2_grpc


class LogService(logs_pb2_grpc.LogServiceServicer):
    def SendLog(self, request, context):
        logging.info(
            "log received level=%s source=%s message=%s",
            request.level,
            request.source,
            request.message,
        )

        if not request.message:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details("message is required")
            return logs_pb2.LogResponse(
                accepted=False,
                message="message is required",
            )

        return logs_pb2.LogResponse(
            accepted=True,
            message="log accepted",
        )


def serve():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10),
        interceptors=(LoggingInterceptor(),),
    )
    logs_pb2_grpc.add_LogServiceServicer_to_server(LogService(), server)

    address = "127.0.0.1:50051"
    server.add_insecure_port(address)
    server.start()
    logging.info("gRPC server listening on %s", address)

    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        logging.info("stopping gRPC server")
        server.stop(grace=3)


if __name__ == "__main__":
    serve()
