# aws-lambda-discord-webhook
AWS Lambda function listing AWS' [health status](https://health.aws.amazon.com/health/status) via RSS, highlighting items based on keywords. 

# Usage
- Specify your Discord Webhook as `discord_url`.
- Create AWS Lambda function with Python runtime.

For regular updates, schedule the function in Amazon EventBridge.
