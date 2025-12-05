import logging
from typing import Any, Dict

import boto3
from botocore.exceptions import BotoCoreError, ClientError

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

sts_client = boto3.client("sts")


def lambda_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Basic handler that calls STS to prove AWS SDK + OTEL instrumentation path.
    """
    try:
        identity = sts_client.get_caller_identity()
        logger.info("STS identity lookup succeeded", extra={"identity": identity})
        return {
            "message": "hello from python otel smoke test",
            "account": identity.get("Account"),
            "user_arn": identity.get("Arn"),
            "event_echo": event,
        }
    except (ClientError, BotoCoreError) as exc:
        # Surface the failure while keeping the exception for Lambda error reporting.
        logger.exception("STS identity lookup failed")
        raise
