# DevOps Kubernetes Platform

## Overview

This project demonstrates a production-style Kubernetes deployment of a FastAPI application.

It includes:

- Kubernetes Deployment with replicas
- Service-based load balancing
- NGINX Ingress routing
- ConfigMap for externalized configuration
- Secret for sensitive environment variables
- Horizontal Pod Autoscaler (CPU-based)
- Metrics Server integration
- Rolling updates with zero downtime

---

## Architecture

Client  
↓  
Ingress (NGINX)  
↓  
Service (ClusterIP / NodePort)  
↓  
Deployment (Pods)  
↓  
FastAPI Containers  

Autoscaling controlled by HPA based on CPU utilization.

---

## Features Demonstrated

- Declarative infrastructure (YAML-based resources)
- Self-healing pods
- Rolling updates
- Environment injection via ConfigMap
- Secure secret injection
- Automatic horizontal scaling
- Load balancing across replicas
- Metrics-based scaling decisions

---

## Run Locally (kind)

Create cluster:

```bash
kind create cluster --name devops-cluster
```

Deploy resources:

```bash
kubectl apply -f k8s/
```

Port-forward ingress (for local testing):

```bash
kubectl port-forward -n ingress-nginx service/ingress-nginx-controller 8085:80
```

Access:

http://fastapi.local

---

## Scaling Demonstration

HPA configuration:

- Min replicas: 2
- Max replicas: 6
- Target CPU utilization: 10%

Under load, replicas scale automatically.

Verify:

```bash
kubectl get hpa
kubectl get pods
```

---

## DevOps Concepts Demonstrated

- Kubernetes orchestration
- Configuration management
- Secret management
- Horizontal autoscaling
- Observability integration
- Cloud-native architecture patterns

---

## Future Improvements

- Deploy to AWS EKS
- Use Helm charts
- Implement CI/CD to build and push images to registry
- Add TLS termination with cert-manager
- Separate dev / staging / production environments