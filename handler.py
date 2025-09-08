import json


def hello(event, context):
    body = {
        "message": "Hello Dosto! Welcome to serverless project"
    }

    response = {"statusCode": 200, "body": json.dumps(body)}

    return response
