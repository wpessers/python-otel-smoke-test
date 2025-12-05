# Python OTEL Smoke Test Lambda

Minimal AWS SAM stack to deploy a Python 3.14 Lambda that calls `sts:GetCallerIdentity` to check telemetry emitted through OpenTelemetry Python Instrumentation Lambda layer.

## Prerequisites
- AWS SAM CLI
- Python 3.14 toolchain (for local builds) or Docker for SAM's build container
- Layer artifact built from source (zip file) at:
  - `layers/opentelemetry-python-layer.zip`

## Deploy
1. Build:
   ```bash
   sam build
   ```
2. Deploy (guided once, then re-use saved config):
   ```bash
   sam deploy --guided \
     --stack-name python-otel-smoke-test
   ```
   SAM will create/reuse a managed S3 bucket for artifacts; no manual bucket configuration is needed.
3. Invoke the Lambda function:
   ```bash
   aws lambda invoke --function-name <stack-name>-HelloWorldFunction response.json
   cat response.json
   ```
   Tail logs (optional):
   ```bash
   aws logs tail /aws/lambda/<stack-name>-HelloWorldFunction --follow
   ```
