# k8s-observability-and-devops-assessment (Kustomize + Minikube)

This archive contains:
- `proxy-telemetry/` (Envoy sidecar + vendor proxy pools + Prometheus/Grafana + load generator)
- `microservices-platform/` (React+Nginx, Node API, Python worker, Postgres, RabbitMQ) with Kustomize and CI/CD.

## Quickstart (Minikube)

```bash
# Point docker to minikube for fast builds
eval $(minikube -p minikube docker-env)

# Build loadgen image
docker build -t proxy-telemetry-loadgen:latest proxy-telemetry/loadgen

# Deploy proxy telemetry stack
kubectl apply -k proxy-telemetry/kustomize/overlays/minikube

# Build app images
docker build -t api-service:latest       microservices-platform/api-service
docker build -t worker-service:latest    microservices-platform/worker-service
docker build -t frontend-service:latest  microservices-platform/frontend-service

# Enable ingress and deploy app
minikube addons enable ingress
kubectl apply -k microservices-platform/kustomize/overlays/minikube

# Access Grafana
kubectl -n crawlers port-forward deploy/grafana 3000:3000
# Access app via Ingress
echo "$(minikube ip) app.local" | sudo tee -a /etc/hosts
open http://app.local/
```
