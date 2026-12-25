# Lab 05: Integrated Production Engineering

## Engineering Questions

### 1. What is the role of GitHub?
I use GitHub to keep my code in one place and track the changes I make.

### 2. What triggers the pipeline?
Whenever I push my code to the master branch, the pipeline runs automatically without me having to start it manually.

### 3. Why do we test before deployment?
The idea is to catch mistakes early rather than allow a broken application to reach users.

### 4. What is the role of Docker?
Docker allows me to package my application so it can run the same way on my laptop and in the cloud.

### 5. Why do we use ECR?
I use ECR to store my Docker images in AWS so they can be accessed when needed for deployment.

### 6. How does the image reach ECS?
ECS uses a task definition to identify which image to pull from ECR. Once the correct permissions are in place, ECS can run the application as a container.

### 7. How do I know the application is working?
I check whether the container is running, review its logs and test the application. 
In my case, I received a 200 OK response and successfully opened the application in my browser.

### 8. What if the new version fails?
I would go back to the previous working version, investigate what went wrong and fix the issue before deploying again.

## Conclusion
What I learned from this lab is that production engineering is not just about deploying an application. 
It is also about testing it, managing different versions and making sure it works before users access it. 
I now have a better understanding of how these tools work together in a real production environment.

## GitHub Repository
https://github.com/Vabs92/Terraform-Engineering-Labs
