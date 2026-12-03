Lab 17: Building a Multi-Container Application with Docker

1. Introduction

In this lab, I worked on running a web application and a database in separate Docker containers.

I used Docker Compose to manage both containers and make sure they could communicate with each other.

The main aim was to understand how different containers work together to run one application.

2. Tools I Used

- Docker and Docker Compose
- Python
- PostgreSQL 16
- Ubuntu through WSL

3. What I Built

I worked with two containers:

Web container

This container runs the Python web application. It uses port 5000 to make the application accessible.

Database container

This container runs PostgreSQL 16 and is responsible for storing the application's data.

I connected both containers using a Docker network called:

"day-17-multi-container_app-net"

4. What I Did and Tested

Checking the containers

I used:

docker compose ps

This allowed me to check whether my containers were running.

I confirmed that the web container was running and the database container was healthy.

Checking the Docker network

I used:

docker network ls

This helped me confirm that my Docker network had been created successfully.

Testing communication between containers

I wanted to check whether the web container could find the database using its service name, "db".

I ran:

"docker compose exec web python -c "import socket; print(socket.gethostbyname('db'))""

The result was:

"172.18.0.2"

This showed me that Docker could find the database using its service name.

Testing the database connection

Next, I wanted to make sure the web container could actually connect to the database.

I ran a Python command to test the connection to "db" on port "5432".

The result was:

"Database connection successful"

This confirmed that the two containers could communicate successfully.

5. What I Learned

During this lab,

I learned that Docker Compose makes it easier to run multiple containers as part of one application.

I also learned that containers can communicate with each other through a Docker network without needing to use their IP addresses directly.

One important thing I understood was the difference between finding a container through DNS and actually establishing a connection to it.

I also gained more confidence working with Docker commands and troubleshooting issues in the terminal.

6. Conclusion

I successfully completed the main practical tasks in this lab.

My web and database containers were running, the database was healthy, and I was able to confirm communication between the two containers.

This lab helped me understand how applications use different services behind the scenes and how Docker allows those services to work together.

7. Evidence

I saved screenshots of my practical work in the evidence folder:

- day17-database-recreated.png
- day17-persistence-test.png
- day17-network-containers.png
- day17-database-connectivity.png
