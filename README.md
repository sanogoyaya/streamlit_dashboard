## Part 1: Run the application locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The application opens at http://localhost:8501.


## Part 2: Docker

**Build the image**

docker build -t myregistry/data-apps:SYV0 .
docker images


**Run the container**

docker run -d --name dashboard -p 8080:8501 myregistry/data-apps:SYV0
docker ps

The application opens at http://localhost:8080.

**Push the image to Docker Hub**

docker login
docker tag myregistry/data-apps:SYV0 sanogoceo/data-apps:SYV0
docker push sanogoceo/data-apps:SYV0

## Part 3: Kubernetes

minikube start
kubectl apply -f k8s-dashboard.yaml
kubectl get deployments
kubectl get pods
kubectl get svc
minikube service streamlit-dashboard-service

## Part 4: Git and automation

**Version control**

git init
git add .
git commit -m "Initial commit"
git log --oneline
```

**Automated build and push**

chmod +x build_and_push.sh
./build_and_push.sh

