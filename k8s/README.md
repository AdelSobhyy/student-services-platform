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
kubectl get all,cm,secret -n student-services
minikube service frontend -n student-services --url
```

The manifests use only the frontend NodePort (`30080`). Its Nginx config
proxies `/services/<name>/...` to the matching internal ClusterIP service.

Scale and demonstrate deployment history with:

```powershell
kubectl scale deployment user-service --replicas=3 -n student-services
kubectl get pods,endpoints -n student-services
kubectl set image deployment/user-service user-service=ssp-user:v2 -n student-services
kubectl rollout status deployment/user-service -n student-services
kubectl rollout history deployment/user-service -n student-services
kubectl rollout undo deployment/user-service -n student-services
```
