Day 20 – Kubernetes Deployment and Service

1. Introduction

In this lab, I worked with Kubernetes to understand how it manages applications running inside containers. 
I used an Nginx application to practise creating deployments, 
exposing applications, scaling workloads and testing how Kubernetes responds when a Pod is deleted.

2. Tools and Environment

For this practical, I used:

- Killercoda Kubernetes Playground
- Kubernetes
- kubectl
- Nginx container image

3. Creating the Application

I started by creating a Deployment called "web-app" using the Nginx image. 

I configured it to run two replicas, which means Kubernetes would run two copies of the application.

kubectl create deployment web-app --image=nginx --replicas=2

This helped me understand how Kubernetes uses Deployments to manage application Pods.

4. Exposing the Application

After creating the Deployment, I exposed it using a NodePort Service.

kubectl expose deployment web-app --type=NodePort --port=80

This allowed me to access the Nginx application through a port on the Kubernetes node.

5. Scaling the Application

I then increased the number of replicas from two to three.

kubectl scale deployment web-app --replicas=3

I checked the Pods and confirmed that Kubernetes had created three running copies of the application.

This showed me how an application can be scaled when more capacity is needed.

6. Testing Application Traffic

I used the "curl" command to test the application through its NodePort.

The Nginx welcome page appeared in the terminal. This confirmed that the application was running and responding to requests.

7. Testing Kubernetes Self-Healing

I also tested what happens when one of the application Pods is deleted.

After deleting a Pod, I checked the Deployment again and saw Kubernetes create a replacement. This helped me understand how Kubernetes maintains the desired number of application replicas without requiring me to create the replacement manually.

8. What I Learned

This practical helped me understand how different Kubernetes components work together.

I learned that:

- A Deployment manages the application and makes sure the required number of Pods are running.
- Pods provide the environment where containers run.
- Services provide a way to access applications running inside the cluster.
- NodePort allows access to a Service through a port on the node.
- Scaling makes it possible to run more copies of an application.
- Kubernetes can replace deleted Pods to help keep an application running.

9. Real-World Experience

In a real working environment, a company can use Kubernetes to run applications that need to remain available to users. If more users access an application, the team can increase the number of replicas. If a Pod stops running or is deleted, Kubernetes can create another one to maintain the required number.

10. Conclusion

Overall, this lab gave me practical experience with Kubernetes Deployments, Services, scaling and self-healing. I now have a better understanding of how Kubernetes helps manage containerised applications and keeps them running.
