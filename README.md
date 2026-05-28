# py-grpc-logs

A minimal Python gRPC server with server-side logging middleware.

## What It Includes

- A `LogService` gRPC API.
- A `SendLog` RPC for submitting a log message.
- A `LoggingInterceptor` that logs:
  - RPC method name
  - request metadata
  - request duration
  - success or failure status
  - exception details for failed calls
- A sample client for local testing.

## Setup

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Generate gRPC Code

```sh
python -m grpc_tools.protoc \
  -I proto \
  --python_out=proto \
  --grpc_python_out=proto \
  proto/logs.proto
```

This generates:

- `proto/logs_pb2.py`
- `proto/logs_pb2_grpc.py`

## Run the Server

```sh
python server.py
```

The server listens on:

```text
127.0.0.1:50051
```

## Run the Client

Open another terminal with the virtual environment activated, then run:

```sh
python client.py
```

Expected client output:

```text
server response accepted=True message=log accepted
server error code=StatusCode.INVALID_ARGUMENT details=message is required
```

Expected server logs include lines similar to:

```text
rpc started method=/logs.LogService/SendLog metadata={...}
log received level=INFO source=client.py message=hello from the sample client
rpc completed method=/logs.LogService/SendLog status=StatusCode.OK duration_ms=...
rpc started method=/logs.LogService/SendLog metadata={...}
log received level=INFO source=client.py message=
rpc completed method=/logs.LogService/SendLog status=StatusCode.INVALID_ARGUMENT duration_ms=...
```

## Project Layout

```text
.
├── client.py
├── logging_interceptor.py
├── proto
│   ├── __init__.py
│   └── logs.proto
├── README.md
├── requirements.txt
└── server.py
```
