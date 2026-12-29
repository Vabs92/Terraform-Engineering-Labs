## Introduction

In this lab, I learned how to run a Kubernetes application on AWS using Amazon EKS. 

I also learned how EC2, VPC and IAM work together to support the cluster.

## Lab Environment
- Region: Stockholm (eu-north-1)
- Cluster: mzuca-eks-lab
- Kubernetes version: 1.37
- Node group: mzuca-workers
- Two c7i-flex.large worker nodes
- Application: NGINX

## What I Did

I created an EKS cluster and connected to it using kubectl. I checked the worker nodes, system pods, networking and IAM configuration. 

Once everything was working, I deployed NGINX and tested it from inside the cluster. 

I received the NGINX welcome page, which confirmed that my application was working.

## Challenge I Faced

When I first created the cluster, the worker nodes failed because my AWS Free Plan did not support the t3.medium instance type. 

I checked the error and discovered that the control plane was still working.

Instead of starting from scratch, I deleted only the failed node group and replaced it with two supported c7i-flex.large instances. 

Both nodes became Ready, and I was able to continue with the lab.

## Engineering Questions

### 1. What does Amazon EKS manage?

Amazon EKS manages the Kubernetes control plane for me, so I do not have to build and maintain it myself.

### 2. What is the responsibility of worker nodes?

Worker nodes provide the computing power needed to run application pods.

### 3. Why use managed node groups?

Managed node groups make it easier to create, update and replace worker nodes. This reduces the amount of work an engineer has to do manually.

### 4. How does a VPC support EKS?

The VPC provides the network where the cluster and its workers communicate. Subnets and security groups help organise and control that communication.

### 5. What is the difference between IAM and Kubernetes RBAC?

IAM helps verify who is accessing the cluster, while Kubernetes RBAC determines what that person or identity is allowed to do inside it.

### 6. Why are excessive permissions dangerous?

Giving worker nodes too many permissions increases the damage that could be caused if a node is compromised. 

They should only have the permissions they need.

### 7. What should an organisation consider before using EKS?

It should consider security, availability, scaling, monitoring and the cost of running the cluster and its resources.


## Production Environment

In a real production environment, I would place worker nodes in private subnets across different Availability Zones. I would run multiple application replicas so the application can remain available if a worker fails.

I would restrict access to the Kubernetes API, use IAM and RBAC to control administrative permissions, 

and give applications their own limited AWS permissions through EKS Pod Identity. 

I would also use monitoring, logging and scaling to keep the application healthy as demand changes.

## Cleanup

After testing the application, I removed the Kubernetes resources and deleted the EKS cluster. 

I verified that the cluster and its dedicated VPC were no longer available to avoid wasting AWS credits.

## Conclusion

What stood out for me in this lab was learning how to investigate a problem instead of recreating everything when something fails. 

I now understand better how Kubernetes runs on AWS and why security, troubleshooting and cost management are important in cloud engineering.
