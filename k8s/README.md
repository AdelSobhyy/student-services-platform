# Minikube deployment

Build the images into Minikube's container runtime, then apply the complete
Kustomize overlay. Kustomize embeds each service's checked-in `db/init.sql` as
the matching database ConfigMap.

```powershell
minikube start --cpus=4 --memory=4096
minikube image build -t ssp-user:v1 services/user-service
minikube image build -t ssp-accommodation:v1 services/accommodation-service
minikube image build -t ssp-transport:v1 services/transport-service
minikube image build -t ssp-club:v1 services/club-service
minikube image build -t ssp-dining:v1 services/dining-service
minikube image build -t ssp-communication:v1 services/communication-service
minikube image build -t ssp-library:v1 services/library-service
minikube image build -t ssp-payment:v1 services/payment-service
minikube image build -t ssp-frontend:v1 frontend
kubectl apply -k .
kubectl get deployments,pods,services -n student-services
minikube service frontend -n student-services --url
```

Database Deployments are intended for this isolated demo and do not define PersistentVolumeClaims. Database data is not guaranteed to survive database pod replacement; Compose uses named database volumes.

The manifests use only the frontend NodePort (`30080`). Its Nginx config
proxies `/services/<name>/...` to the matching internal ClusterIP service.

Scale and demonstrate deployment history with the following commands. First make sure all deployments are ready (`kubectl get deployments -n student-services`). Build the v2 image in Minikube before updating; use a verified revision if demonstrating a functional code change. Rebuilding unchanged code under v2 demonstrates only a tag-based rollout, not a new feature.

```powershell
kubectl scale deployment user-service --replicas=3 -n student-services
kubectl rollout status deployment/user-service -n student-services --timeout=180s
kubectl get pods,endpoints -n student-services
minikube image build -t ssp-user:v2 services/user-service
kubectl set image deployment/user-service user-service=ssp-user:v2 -n student-services
kubectl rollout status deployment/user-service -n student-services
kubectl rollout history deployment/user-service -n student-services
kubectl rollout undo deployment/user-service -n student-services
kubectl rollout status deployment/user-service -n student-services --timeout=180s
kubectl get deployment user-service -n student-services -o jsonpath='{.spec.template.spec.containers[0].image}'
kubectl scale deployment user-service --replicas=1 -n student-services
kubectl rollout status deployment/user-service -n student-services --timeout=180s
```
