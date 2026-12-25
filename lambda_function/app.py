import json


def lambda_handler(event, context):
    name = event.get('name', 'World')
    return {
        'statusCode': 200,
        'body': f'Hello, {name}! Welcome to DevOps serverless! Now deployed using Terraform and GitHub Actions.'
    }
