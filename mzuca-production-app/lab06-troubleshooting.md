# Lab 06: Production Troubleshooting

## Challenge 1: Missing application file

The pipeline failed at the application file check with exit code 1. 

I checked the GitHub Actions logs and found that the pipeline was looking for index.html, but I had renamed it to home.html.

My solution is to restore the original filename, commit the change and run the pipeline again.

## Challenge 2: Dockerfile failure

The Docker build failed because I renamed the Dockerfile. Docker could no longer find the instructions needed to build the image. 

To fix the problem, I need to restore the original Dockerfile and try the build again.

## Challenge 3: Port conflict

The second container could not start because the first container was already using host port 8080. 

I inspected the containers and their port mappings to identify the problem.

To resolve the conflict, I can stop the first container or assign a different host port to the second container.

After stopping the first container, I recreated the second container with the correct port mapping. 

I tested port 8080 and received HTTP 200 OK, confirming that the issue was resolved.

## Challenge 4: ECR Authentication Failure

If Docker fails to log in to ECR, I would first check my AWS CLI configuration and make sure I am using the correct account and region. 

I would then check my IAM permissions and whether my ECR authentication token has expired. If it has expired, 

I would log in again using a fresh token and retry the operation.

## Challenge 5: Application Unavailable

I would first check whether the container is running and inspect its logs for errors. Next, 

I would check the network connection, port mappings and health checks to see why the application is not responding. 

I would also verify the deployment configuration and image version. 

If a recent deployment caused the problem, I would roll back to a known working version and test the application again.

## Troubleshooting Questions

1. A build failure happens when the system cannot build the application. A test failure happens when the application does not meet the expected test requirements.

2. Docker may fail to build an image if the Dockerfile is missing or contains errors.

3. Just because a container is running does not mean the application is working. I still need to check the logs, ports and network connection.

4. A port conflict happens when two containers or services try to use the same port on the host.

5. ECR authentication allows me to securely access my private Docker images in AWS.

6. If a new deployment causes problems, a rollback allows me to return to the previous working version.
