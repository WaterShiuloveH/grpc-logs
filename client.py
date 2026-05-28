import logging
import sys
from pathlib import Path

import grpc

sys.path.insert(0, str(Path(__file__).resolve().parent / "proto"))
import logs_pb2
import logs_pb2_grpc


def send_log():
    with grpc.insecure_channel("127.0.0.1:50051") as channel:
        stub = logs_pb2_grpc.LogServiceStub(channel)
        requests = (
            logs_pb2.LogRequest(
                level="INFO",
                message="hello from the sample client",
                source="client.py",
            ),
            logs_pb2.LogRequest(
                level="INFO",
                message="",
                source="client.py",
            ),
        )

        for index, request in enumerate(requests, start=1):
            try:
                response = stub.SendLog(
                    request,
                    metadata=(("request-id", f"demo-request-{index}"),),
                )
                logging.info(
                    "server response accepted=%s message=%s",
                    response.accepted,
                    response.message,
                )
            except grpc.RpcError as exc:
                logging.info(
                    "server error code=%s details=%s",
                    exc.code(),
                    exc.details(),
                )


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    send_log()
