#Lab 04 – Amazon ECR

#Objective

The purpose of this lab was to learn how to store and manage Docker images in AWS using Amazon ECR.

#Implementation

I created a private ECR repository, connected Docker to AWS, and successfully uploaded two image versions, v1 and v2.

#Challenge and Solution

I initially faced an AccessDenied error when creating the repository. 

After investigating, I discovered that my new AWS account was assigned to the Stockholm Region instead of North Virginia. 
Changing the Region resolved the issue.

#Conclusion

This lab helped me understand how Docker images are stored and managed in the cloud. 
It also improved my troubleshooting skills and showed me why checking AWS account configurations is important in real-world cloud engineering.
