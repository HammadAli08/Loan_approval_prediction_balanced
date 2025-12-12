# Quick Start Guide

Get the Loan Approval Prediction System up and running in minutes!

## 🚀 Quick Start (3 Steps)

### Option 1: Local Development

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
python app.py

# 3. Open browser
# Visit: http://localhost:5000/loan_prediction
```

### Option 2: Docker (Recommended)

```bash
# 1. Build and run
docker-compose up -d

# 2. Open browser
# Visit: http://localhost:8000/loan_prediction

# 3. View logs (optional)
docker-compose logs -f
```

## ⚡ First Time Setup

### Prerequisites
- Python 3.11+ OR Docker
- Git (for cloning)

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd ML_Project
```

2. **Choose your method:**

**Method A: Python Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

**Method B: Docker**
```bash
docker-compose up -d
```

## 🎯 Using the Application

1. **Navigate to the prediction page:**
   - Local: `http://localhost:5000/loan_prediction`
   - Docker: `http://localhost:8000/loan_prediction`

2. **Fill in the form with sample data:**
   ```
   Loan ID: 12345
   Number of Dependents: 2
   Annual Income: 600000
   Loan Amount: 5000000
   Loan Term: 12 (months)
   CIBIL Score: 750
   Residential Assets Value: 2000000
   Commercial Assets Value: 500000
   Luxury Assets Value: 300000
   Bank Asset Value: 1000000
   Education: Graduate
   Self Employed: No
   ```

3. **Click "Predict"** to get the loan approval prediction

## 🔧 Training the Model

If you need to train/retrain the model:

```bash
# Make sure dataset exists at: src/Notebook/data/loan_approval_dataset.csv
python src/Components/data_ingestion.py
```

This will:
- Load and split the data
- Transform features
- Train multiple models
- Save the best model to `artifacts/`

## 📊 Verify Installation

Run the deployment test:
```bash
python test_deployment.py
```

This checks:
- ✅ Project structure
- ✅ Python syntax
- ✅ Dependencies
- ✅ Model artifacts
- ✅ Docker configuration

## 🐳 Docker Commands

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild after changes
docker-compose up -d --build

# Check health
curl http://localhost:8000/health
```

## 🌐 API Endpoints

```bash
# Health check
curl http://localhost:8000/health

# Home page
curl http://localhost:8000/

# Prediction form (GET)
curl http://localhost:8000/loan_prediction

# Make prediction (POST)
curl -X POST http://localhost:8000/loan_prediction \
  -d "loan_id=12345&no_of_dependents=2&income_annum=600000&..."
```

## 🔍 Troubleshooting

**Port already in use:**
```bash
# For local Python
# Change port in app.py (line 45): app.run(host='0.0.0.0', port=5001)

# For Docker
# Change port in docker-compose.yml: "8001:8000"
```

**Module not found:**
```bash
pip install -r requirements.txt
```

**Model not found:**
```bash
python src/Components/data_ingestion.py
```

**Docker issues:**
```bash
docker-compose down
docker system prune -a
docker-compose up -d --build
```

## 📁 Project Structure

```
ML_Project/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose config
├── src/                   # Source code
│   ├── Components/        # ML pipeline components
│   └── Pipeline/          # Prediction pipeline
├── templates/             # HTML templates
├── artifacts/             # Trained models
└── logs/                  # Application logs
```

## 🎓 Next Steps

1. **Customize the model:**
   - Modify `src/Components/model_trainer.py`
   - Add new algorithms or hyperparameters

2. **Deploy to cloud:**
   - See `DEPLOYMENT.md` for detailed guides
   - Azure, AWS, GCP, Heroku supported

3. **Add features:**
   - API authentication
   - Database integration
   - Advanced logging

## 📚 Documentation

- **Full README:** `Readme.md`
- **Deployment Guide:** `DEPLOYMENT.md`
- **Test Script:** `test_deployment.py`

## 💡 Tips

- Use Docker for consistent environment
- Check logs regularly: `docker-compose logs -f`
- Test health endpoint: `curl http://localhost:8000/health`
- Keep dependencies updated
- Version your models in `artifacts/`

## 🆘 Getting Help

1. Check the logs: `docker-compose logs -f` or `logs/` directory
2. Run tests: `python test_deployment.py`
3. Review documentation: `Readme.md` and `DEPLOYMENT.md`
4. Contact: hammadalitahir8@gmail.com

---

**Ready to deploy?** See `DEPLOYMENT.md` for production deployment guides!
