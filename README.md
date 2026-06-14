# 🍽️ Restaurant App — DevOps Final Project

FastAPI + HTML frontend + PostgreSQL on AWS ECS, with Terraform and GitHub Actions CI/CD.

---

## 🚀 Local Development

```bash
docker compose up --build
```

Open **http://localhost:8000**

---

## ☁️ AWS Deployment (one-time setup)

### Prerequisites

- [AWS CLI](https://aws.amazon.com/cli/) configured (`aws configure`)
- [Terraform](https://developer.hashicorp.com/terraform/downloads) installed
- Docker (for first manual push) **or** use the CodeBuild one-liner below

### Step 1 — Create AWS infrastructure

```bash
cd terraform
terraform init
terraform apply -var="db_password=YourSecurePass123"
terraform output
```

This creates: VPC, ALB, RDS PostgreSQL, ECR, ECS Fargate service.

Save the **`app_url`** from the output — that is your live site.

### Step 2 — Push the first Docker image

GitHub Actions handles future pushes. For the **first deploy**, push an image once:

```bash
# From project root
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin $(terraform -chdir=terraform output -raw backend_ecr_url | cut -d/ -f1)

docker build -t restaurant-backend ./backend
docker tag restaurant-backend:latest $(terraform -chdir=terraform output -raw backend_ecr_url):latest
docker push $(terraform -chdir=terraform output -raw backend_ecr_url):latest

aws ecs update-service --cluster restaurant-cluster --service restaurant-service --force-new-deployment --region us-east-1
```

### Step 3 — GitHub Actions CI/CD

1. Create a GitHub repo and push this project:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USER/restaurant-app.git
git push -u origin main
```

2. In GitHub → **Settings → Secrets and variables → Actions**, add:

| Secret | Value |
|--------|-------|
| `AWS_ACCESS_KEY_ID` | IAM access key |
| `AWS_SECRET_ACCESS_KEY` | IAM secret key |

3. IAM user needs these policies:
   - `AmazonEC2ContainerRegistryPowerUser`
   - `AmazonECS_FullAccess`

4. Every push to **`main`** will:
   - Run tests
   - Build & push Docker image to ECR
   - Redeploy ECS automatically

---

## 🔄 CI/CD flow

```
git push main → GitHub Actions → ECR (new image) → ECS redeploy → app_url
```

Terraform is **not** run by CI/CD — run `terraform apply` only when infrastructure changes.

---

## 🧹 Cleanup

```bash
cd terraform
terraform destroy -var="db_password=YourSecurePass123"
```

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Web UI |
| GET | `/menu` | List menu items |
| POST | `/menu` | Add menu item |
| DELETE | `/menu/{id}` | Delete menu item |
| GET | `/orders` | List orders |
| POST | `/orders` | Place order |
| PUT | `/orders/{id}/status` | Update order status |
| GET | `/health` | Health check |
| GET | `/docs` | Swagger UI |
