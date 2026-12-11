import boto3
from botocore.exceptions import BotoCoreError, ClientError, NoCredentialsError, PartialCredentialsError

client = boto3.client('bedrock-runtime', region_name='us-west-2')

def add_user_message(messages, text):
    user_message = {
        "role": "user",
        "content": [
            {
                "text": text'
            }
        ]
    }
messages.append(user_message)


def add_assistant_message(messages, text):
    assistant_message = {
        "role": "assistant",
        "content": [
            {
                "text": text
            }
        ]
    }
    messages.append(assistant_message)  
messages.append(assistant_message)



def chat(messages):
    response = client.converse(
    modelId=model_id,
    messages=messages
    )
    return(response['output']['message']['content'][0]['text'])
