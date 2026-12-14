# Deploy to AWS (App Runner)

1. Create an AWS account, install the AWS CLI and run `aws configure`.
2. Create an ECR repository: `aws ecr create-repository --repository-name ai-service`
3. Log in, build and push (replace ACCOUNT and REGION):
   ```bash
   aws ecr get-login-password | docker login --username AWS --password-stdin ACCOUNT.dkr.ecr.REGION.amazonaws.com
   docker build -t ai-service .
   docker tag ai-service:latest ACCOUNT.dkr.ecr.REGION.amazonaws.com/ai-service:v1
   docker push ACCOUNT.dkr.ecr.REGION.amazonaws.com/ai-service:v1
   ```
4. In the App Runner console, create a service from your ECR image, port 8000, health check path `/health`.
5. Open the App Runner URL + `/health`.
6. Add a deploy job to CI with `aws-actions/configure-aws-credentials`, using GitHub secrets.

Set a billing alarm in AWS Budgets before you start.
