import json
import boto3
import logging
import traceback

LOGGER = logging.getLogger('sLogger')


def invoke_lambda(lambda_arn: str, payload: dict) -> dict:
    try:
        lambda_resource = boto3.client('lambda')
        LOGGER.info(f"Calling Lambda function --> arn: {lambda_arn}")

        requisition_stream = lambda_resource.invoke(
            FunctionName=lambda_arn,
            InvocationType='RequestResponse',
            Payload=json.dumps(payload)
        )

        response = json.loads(requisition_stream['Payload'].read())
        LOGGER.debug("Lambda function sucessfully executed")

        if not response:
            return []

        return response.get("data")

    except Exception as error:
        LOGGER.critical(
            f"Failed to call Lambda function --> arn: {lambda_arn} with exception: {traceback.format_exc()}")
        return []
