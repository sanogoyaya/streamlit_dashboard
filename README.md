# Software Projects Dashboard

A single-page Streamlit dashboard, packaged with Docker and deployed on Kubernetes (Minikube).

**Author:** Sanogo Yaya

## Project files

| File | Purpose |
|---|---|
| `app.py` | Streamlit application |
| `requirements.txt` | Python dependencies (streamlit, pandas) |
| `Dockerfile` | Instructions to build the image |
| `.dockerignore` | Files excluded from the image |
| `k8s-dashboard.yaml` | Kubernetes Deployment and Service |
| `build_and_push.sh` | Script that builds and pushes the image |
| `.gitignore` | Files excluded from Git |
| `screenshots/` | Proof of execution |

## Part 1: Run the application locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The application opens at http://localhost:8501.

Proof: [requirements.txt](screenshots/Part1.1.png), [app.py](screenshots/Part1.2%20and%201.3.png), [running application](screenshots/part%201.2%20and1.3%20output.png)

## Part 2: Docker

**Build the image**

```bash
docker build -t myregistry/data-apps:SYV0 .
docker images
```

**Run the container**

```bash
docker run -d --name dashboard -p 8080:8501 myregistry/data-apps:SYV0
docker ps
```

The application opens at http://localhost:8080.

**Push the image to Docker Hub**

```bash
docker login
docker tag myregistry/data-apps:SYV0 sanogoceo/data-apps:SYV0
docker push sanogoceo/data-apps:SYV0
```

`myregistry` is a placeholder name. Docker Hub only accepts a push to the logged-in account, so the image was retagged with the username `sanogoceo`.

Proof: [Dockerfile](screenshots/Part%202.1.png), [.dockerignore](screenshots/Part%202.1.1.png), [build](screenshots/2.3.png), [image list](screenshots/docker%20image.png), [push](screenshots/Part%202.4.png)

## Part 3: Kubernetes

```bash
minikube start
kubectl apply -f k8s-dashboard.yaml
kubectl get deployments
kubectl get pods
kubectl get svc
minikube service streamlit-dashboard-service
```

Proof: [manifest](screenshots/3.1.png), [deployment](screenshots/3.2.png)

## Part 4: Git and automation

**Version control**

```bash
git init
git add .
git commit -m "Initial commit"
git log --oneline
```

**Automated build and push**

```bash
chmod +x build_and_push.sh
./build_and_push.sh
```

The script builds the image `sanogoceo/data-apps:SYV1` and pushes it to Docker Hub.

Proof: [.gitignore](screenshots/part%204.1.png), [script output](screenshots/part%204.2.2.png), [commit history](screenshots/4.3.png)
