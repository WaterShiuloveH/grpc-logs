# Simple Python gRPC Logs Server Implementation Plan

## Goal

Create a simple Python gRPC server that exposes a basic RPC endpoint and uses server-side logging middleware to record request lifecycle details.

## Steps

1. Inspect the project structure
   - Confirm the repository is empty or identify any existing conventions.
   - Decide the simplest file layout for a small Python gRPC example.

2. Define the gRPC API
   - Add a `proto/logs.proto` file.
   - Define a small `LogService` with one RPC method, such as `SendLog`.
   - Include request fields like `level`, `message`, and `source`.
   - Include response fields like `accepted` and `message`.

3. Add Python dependencies
   - Add a dependency file for required packages.
   - Include `grpcio` for runtime support.
   - Include `grpcio-tools` for generating Python code from the proto file.

4. Generate Python gRPC code
   - Generate protobuf message classes from `proto/logs.proto`.
   - Generate gRPC service/client classes from `proto/logs.proto`.
   - Place generated files in a predictable package or module.

5. Implement logging middleware
   - Add a server interceptor for gRPC request logging.
   - Log the RPC method name.
   - Log request metadata when available.
   - Log request duration.
   - Log whether the request completed successfully or failed.
   - Log error details for failed requests.

6. Implement the gRPC server
   - Create a small service implementation for `LogService`.
   - Register the logging interceptor with the gRPC server.
   - Bind the server to a local port, such as `localhost:50051`.
   - Keep the server running until interrupted.

7. Add a sample client
   - Create a simple client script that calls `SendLog`.
   - Send a sample log message to the server.
   - Print the response from the server.

8. Verify locally
   - Install dependencies in a virtual environment.
   - Generate the gRPC Python files.
   - Start the server.
   - Run the client in another terminal.
   - Confirm the client receives a successful response.
   - Confirm the server prints logging middleware output for the request.

9. Document usage
   - Add a README with setup commands.
   - Include commands to generate stubs, start the server, and run the client.
   - Mention the expected middleware log output.

## Expected Files

- `IMPLEMENTATION_PLAN.md`
- `README.md`
- `requirements.txt`
- `proto/logs.proto`
- `generated logs protobuf/grpc Python modules`
- `server.py`
- `client.py`
- `logging_interceptor.py`

## Verification Commands

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m grpc_tools.protoc -I proto --python_out=. --grpc_python_out=. proto/logs.proto
python server.py
python client.py
```
