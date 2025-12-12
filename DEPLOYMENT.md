# Deployment Guide

This guide covers various deployment options for the Loan Approval Prediction System.

## Table of Contents
1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Cloud Deployments](#cloud-deployments)
4. [Production Checklist](#production-checklist)

---

## Local Development

### Prerequisites
- Python 3.11 or higher
- pip package manager
- Virtual environment tool

### Steps

1. **Clone and navigate to project**
```bash
git clone <repository-url>
cd ML_Project
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Train the model (if artifacts don't exist)**
```bash
python src/Components/data_ingestion.py
```

5. **Run the application**
```bash
# Development mode
python app.py

# Production mode with Gunicorn
gunicorn --bind 0.0.0.0:8000 --workers 2 app:app
```

---

## Docker Deployment

### Using Docker

1. **Build the image**
```bash
docker build -t loan-approval-prediction:latest .
```

2. **Run the container**
```bash
docker run -d \
  --name loan-app \
  -p 8000:8000 \
  -v $(pwd)/logs:/app/logs \
  -v $(pwd)/artifacts:/app/artifacts \
  loan-approval-prediction:latest
```

3. **Check logs**
```bash
docker logs -f loan-app
```

4. **Stop and remove**
```bash
docker stop loan-app
docker rm loan-app
```

### Using Docker Compose

1. **Start services**
```bash
docker-compose up -d
```

2. **View logs**
```bash
docker-compose logs -f
```

3. **Stop services**
```bash
docker-compose down
```

4. **Rebuild and restart**
```bash
docker-compose up -d --build
```

---

## Cloud Deployments

### Azure Web Apps (Configured)

The project includes GitHub Actions workflow for automatic deployment.

**Manual Deployment:**

1. **Install Azure CLI**
```bash
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash
```

2. **Login to Azure**
```bash
az login
```

3. **Create Resource Group**
```bash
az group create --name loan-prediction-rg --location eastus
```

4. **Create App Service Plan**
```bash
az appservice plan create \
  --name loan-prediction-plan \
  --resource-group loan-prediction-rg \
  --sku B1 \
  --is-linux
```

5. **Create Web App**
```bash
az webapp create \
  --resource-group loan-prediction-rg \
  --plan loan-prediction-plan \
  --name loan-approval-prediction \
  --runtime "PYTHON:3.11"
```

6. **Deploy code**
```bash
az webapp up \
  --name loan-approval-prediction \
  --resource-group loan-prediction-rg
```

### AWS Elastic Beanstalk

1. **Install EB CLI**
```bash
pip install awsebcli
```

2. **Initialize EB application**
```bash
eb init -p python-3.11 loan-approval-app --region us-east-1
```

3. **Create environment and deploy**
```bash
eb create loan-approval-env
eb deploy
```

4. **Open application**
```bash
eb open
```

5. **View logs**
```bash
eb logs
```

### Google Cloud Run

1. **Install gcloud CLI**
```bash
# Follow: https://cloud.google.com/sdk/docs/install
```

2. **Authenticate**
```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```

3. **Build and deploy**
```bash
gcloud run deploy loan-approval \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Heroku

1. **Install Heroku CLI**
```bash
# Follow: https://devcenter.heroku.com/articles/heroku-cli
```

2. **Login**
```bash
heroku login
```

3. **Create app**
```bash
heroku create loan-approval-prediction
```

4. **Deploy**
```bash
git push heroku main
```

5. **Open app**
```bash
heroku open
```

6. **View logs**
```bash
heroku logs --tail
```

### DigitalOcean App Platform

1. **Create `app.yaml`** (already configured in Dockerfile)

2. **Deploy via CLI**
```bash
doctl apps create --spec app.yaml
```

Or use the web interface:
- Connect your GitHub repository
- Select the branch
- Configure build settings (auto-detected)
- Deploy

---

## Production Checklist

### Before Deployment

- [ ] Update `SECRET_KEY` in environment variables
- [ ] Set `FLASK_ENV=production`
- [ ] Pin all dependency versions in `requirements.txt`
- [ ] Test the application locally
- [ ] Verify model artifacts exist in `artifacts/` directory
- [ ] Review and update `.gitignore` to exclude sensitive files
- [ ] Set up proper logging configuration
- [ ] Configure CORS if needed for API access
- [ ] Set up SSL/TLS certificates
- [ ] Configure firewall rules

### Security

- [ ] Use environment variables for sensitive data
- [ ] Enable HTTPS only
- [ ] Implement rate limiting
- [ ] Add authentication if needed
- [ ] Sanitize user inputs
- [ ] Keep dependencies updated
- [ ] Use secrets management (Azure Key Vault, AWS Secrets Manager, etc.)

### Monitoring

- [ ] Set up application monitoring (Azure Application Insights, CloudWatch, etc.)
- [ ] Configure log aggregation
- [ ] Set up alerts for errors and downtime
- [ ] Monitor resource usage (CPU, memory, disk)
- [ ] Track API response times
- [ ] Monitor model performance metrics

### Performance

- [ ] Configure appropriate number of workers
- [ ] Set up caching if needed
- [ ] Optimize model loading (load once, not per request)
- [ ] Configure auto-scaling
- [ ] Set appropriate timeout values
- [ ] Compress responses

### Backup and Recovery

- [ ] Backup model artifacts regularly
- [ ] Version control for models
- [ ] Document rollback procedures
- [ ] Test disaster recovery plan
- [ ] Keep database backups (if applicable)

---

## Environment Variables

Create a `.env` file (use `.env.example` as template):

```env
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
PORT=8000
LOG_LEVEL=INFO
```

Load in application:
```python
from dotenv import load_dotenv
load_dotenv()
```

---

## Troubleshooting

### Common Issues

**Port already in use:**
```bash
# Find process using port
lsof -i :8000
# Kill process
kill -9 <PID>
```

**Module not found:**
```bash
pip install -r requirements.txt
```

**Permission denied:**
```bash
chmod +x app.py
```

**Docker build fails:**
```bash
# Clear Docker cache
docker system prune -a
# Rebuild
docker build --no-cache -t loan-approval-prediction .
```

---

## Health Checks

Test the deployment:

```bash
# Health check
curl http://your-domain.com/health

# Expected response:
# {"status": "healthy", "service": "loan-approval-prediction"}
```

---

## Scaling

### Horizontal Scaling

**Docker Swarm:**
```bash
docker service create \
  --name loan-app \
  --replicas 3 \
  -p 8000:8000 \
  loan-approval-prediction:latest
```

**Kubernetes:**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: loan-approval
spec:
  replicas: 3
  selector:
    matchLabels:
      app: loan-approval
  template:
    metadata:
      labels:
        app: loan-approval
    spec:
      containers:
      - name: loan-approval
        image: loan-approval-prediction:latest
        ports:
        - containerPort: 8000
```

### Vertical Scaling

Increase resources in your cloud provider's dashboard or configuration files.

---

## Support

For deployment issues:
1. Check application logs
2. Verify all environment variables are set
3. Ensure model artifacts are present
4. Test health endpoint
5. Contact: hammadalitahir8@gmail.com

---

**Last Updated:** December 2025
