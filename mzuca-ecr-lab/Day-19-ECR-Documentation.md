Day 19 – Working with Amazon ECR

Introduction

In this practical, I learned how to take a simple application and prepare it for use in a cloud environment.

I started by creating a small Node.js application. 

I then used Docker to package the application into an image and tested it on my local machine to make sure it was working.

Once everything was running correctly, I created a private repository in Amazon Elastic Container Registry (ECR) and uploaded my Docker image to AWS.

Tools I Used

- Ubuntu Linux
- Node.js and npm
- Docker
- AWS CLI
- Amazon ECR

What I Did

 Checked that Docker and AWS CLI were installed and working.
 Created a simple Node.js application.
 Wrote a Dockerfile with instructions on how to package the application.
 Built a Docker image from the application.
 Ran the container locally and tested it in my browser.
 Created a private repository in Amazon ECR.
 Connected Docker to my AWS account.
 Tagged my Docker image so it could be uploaded to ECR.
 Pushed the image to Amazon ECR.
 Checked the AWS console and confirmed that the image was successfully uploaded.

What I Learned

I learned that Docker helps package an application together with what it needs to run. 

Amazon ECR provides a place to store these Docker images in AWS so they can be used later when deploying applications.

I also learned how Docker, AWS CLI and ECR work together during the process of preparing an application for deployment.

Outcome

I successfully created and tested a Node.js application, packaged it using Docker, and uploaded the image to my private Amazon ECR repository.

This practical helped me understand how applications move from a local development environment into AWS, ready for deployment.
