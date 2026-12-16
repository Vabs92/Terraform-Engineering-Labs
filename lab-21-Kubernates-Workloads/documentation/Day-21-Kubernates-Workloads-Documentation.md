Lab 21 – Kubernetes Workloads

 Introduction

In this lab, I worked with Kubernetes to learn how applications are deployed, managed 
and accessed inside a Kubernetes cluster.
I wanted to understand how different Kubernetes components work together to keep an application running.

Environment Used

 Kubernetes cluster
 kubectl command-line tool
 NGINX container image

 What I Did

During this lab, I completed the following tasks:

 Checked that the Kubernetes cluster was ready.
 Created a namespace called "lab21" to keep the lab resources organised.
 Created a ConfigMap called "app-config" to manage application configuration.
 Created a Secret called "app-secret" to store sensitive configuration information.
 Deployed an application called "web-app".
 Increased the number of application replicas to four.
 Checked that all four Pods were running successfully.
 Created a Service called "web-app-service" to allow access to the application.
 Exposed the application through NodePort 30740.
 Tested the application and confirmed that the NGINX welcome page was displayed.
 Removed the temporary test Pod after completing the test.

 What I Learned

This lab helped me understand how Kubernetes manages applications.
 
I learned that Deployments help maintain the required number of running application instances, 
while Services make it possible to access applications.

I also learned the difference between ConfigMaps and Secrets and 
how they are used to manage application settings and sensitive information.

One important thing I learned is that Kubernetes can run multiple copies of an application. 
This helps improve availability because the application does not depend on a single Pod.

 Conclusion

This lab gave me practical experience with Kubernetes workloads. 
I now have a better understanding of how to deploy applications, manage configurations, scale workloads 
and expose applications through Services.

