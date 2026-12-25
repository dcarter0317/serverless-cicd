import json


def lambda_handler(event, context):
    name = event.get('name', 'World')
    return {
        'statusCode': 200,
        'body': f'Hello, {name}!, Welcome to devops serverless!, Now deployed using terraform and github actions'
    }
