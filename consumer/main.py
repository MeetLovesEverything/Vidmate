import json
import boto3

from secret_keys import SecretKeys

secret_keys = SecretKeys()
sqs_client = boto3.client(
    "sqs",
    region_name=secret_keys.REGION_NAME,
)

ecs_client = boto3.client("ecs",region_name=secret_keys.REGION_NAME,)

def poll_sqs():
    while True:
        response = sqs_client.receive_message(
            QueueUrl=secret_keys.AWS_SQS_VIDEO_PROCESSING_QUEUE,
            MaxNumberOfMessages=1,
            WaitTimeSeconds=10,
        )

        for message in response.get("Messages", []):
            message_body = json.loads(message.get("Body"))

            if (
                "Service" in message_body
                and "Event" in message_body
                and message_body.get("Event") == "s3:TestEvent"
            ):
                sqs_client.delete_message(
                    QueueUrl=secret_keys.AWS_SQS_VIDEO_PROCESSING_QUEUE,
                    ReceiptHandle=message["ReceiptHandle"],
                )
                continue
            if "Records" in message_body:
                s3_record = message_body['Records'][0]['s3']
                bucket_name = s3_record['bucket']['name']
                s3_key = s3_record['object']['key']

                response = ecs_client.run_task(
                    cluster="arn:aws:ecs:ap-south-1:944103138672:cluster/VidmateTranscoderCluster",
                    launchType="FARGATE",
                    taskDefinition="arn:aws:ecs:ap-south-1:944103138672:task-definition/vidmate-video-transcoder:4",
                    overrides={
                        "containerOverrides": [ 
                            {
                                "name": "vidmate-video-transcoder",
                                "environment": [
                                    {"name": "S3_BUCKET", "value": bucket_name},
                                    {"name": "S3_KEY", "value": s3_key},
                                ],
                            }
                        ]
                    },
                    networkConfiguration={
                        "awsvpcConfiguration": {
                            "subnets": [
                                "subnet-03d45e3132f0d7f54",
                                "subnet-0f58b17c5eba3884b",
                                "subnet-00a73c7649c530dc2",
                            ],
                            "assignPublicIp":"ENABLED",
                            "securityGroups":["sg-02ed6f78d948fb503"]
                        }
                    }
                )

                print(response)
                sqs_client.delete_message(
                    QueueUrl=secret_keys.AWS_SQS_VIDEO_PROCESSING_QUEUE,
                    ReceiptHandle=message['ReceiptHandle']
                )
poll_sqs()
