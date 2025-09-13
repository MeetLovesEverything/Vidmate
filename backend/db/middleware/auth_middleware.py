import boto3
from fastapi import Cookie, HTTPException
from secret_keys import SecretKeys

cognito_client = boto3.client("cognito-idp",region_name = SecretKeys().REGION_NAME,)

#private as always called inside a function never directly. used in the endpoints as middleware
def _get_user_from_cognito(access_token: str):
    try:
        user_result = cognito_client.get_user(AccessToken = access_token)
        return {
            attr["Name"]: attr["Value"] for attr in user_result.get("UserAttributes", [])
        }
    except Exception as e:
        raise HTTPException(500, 'Error fetching user')
    
def get_current_user(access_token: str = Cookie(None)):
    if not access_token:
        raise HTTPException(401, 'User not autherised')
    print(access_token)
    return _get_user_from_cognito(access_token)