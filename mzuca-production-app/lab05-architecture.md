```mermaid
flowchart TD
    D[Developer on Ubuntu] -->|Git commit and push| G[GitHub Repository]
    G -->|Push event and source code| A[GitHub Actions]
    A -->|Application files| T[Automated testing]
    T -->|Passed checks| B[Docker build in CI]
    B -->|Build output| C[Docker image: mzuca-web:ci]
    D -->|Local Docker build| L[Docker image: mzuca-production-app:v2]
    L -->|Manual tag and push| E[Amazon ECR: eu-north-1]
    L -->|Docker run| R[Local application: HTTP 200 OK]
    E -.->|Authorised image pull| S[Amazon ECS - proposed deployment]
    D -.->|Task definition| S
```
This diagram shows how my application moves from development to deployment. 
GitHub stores my code, GitHub Actions automatically checks and builds it, and I manually publish my Docker image to ECR. 
For this lab, I tested the application locally and confirmed it was working.
