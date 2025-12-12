#!/usr/bin/env python3
"""
Test script to verify the ML project setup and deployment readiness.
Run this before deploying to ensure everything is configured correctly.
"""

import os
import sys
from pathlib import Path

def test_project_structure():
    """Test if all required files and directories exist."""
    print("🔍 Testing project structure...")
    
    required_files = [
        'app.py',
        'requirements.txt',
        'setup.py',
        'Dockerfile',
        '.dockerignore',
        'docker-compose.yml',
        'Readme.md',
        'DEPLOYMENT.md',
        '.env.example',
        'src/__init__.py',
        'src/Exception.py',
        'src/Logger.py',
        'src/utils.py',
        'src/Components/data_ingestion.py',
        'src/Components/data_transformation.py',
        'src/Components/model_trainer.py',
        'src/Pipeline/predict_pipeline.py',
        'templates/index.html',
        'templates/home.html',
    ]
    
    required_dirs = [
        'src',
        'src/Components',
        'src/Pipeline',
        'templates',
        'artifacts',
        'logs',
    ]
    
    missing_files = []
    missing_dirs = []
    
    for file in required_files:
        if not os.path.isfile(file):
            missing_files.append(file)
    
    for directory in required_dirs:
        if not os.path.isdir(directory):
            missing_dirs.append(directory)
    
    if missing_files:
        print(f"  ❌ Missing files: {', '.join(missing_files)}")
        return False
    
    if missing_dirs:
        print(f"  ❌ Missing directories: {', '.join(missing_dirs)}")
        return False
    
    print("  ✅ All required files and directories exist")
    return True


def test_python_syntax():
    """Test if all Python files have valid syntax."""
    print("\n🔍 Testing Python syntax...")
    
    python_files = []
    for root, dirs, files in os.walk('.'):
        # Skip virtual environments and cache
        dirs[:] = [d for d in dirs if d not in ['venv', '.venv', '__pycache__', '.git', 'env']]
        for file in files:
            if file.endswith('.py'):
                python_files.append(os.path.join(root, file))
    
    errors = []
    for py_file in python_files:
        try:
            with open(py_file, 'r', encoding='utf-8') as f:
                compile(f.read(), py_file, 'exec')
        except SyntaxError as e:
            errors.append(f"{py_file}: {e}")
    
    if errors:
        print("  ❌ Syntax errors found:")
        for error in errors:
            print(f"    - {error}")
        return False
    
    print(f"  ✅ All {len(python_files)} Python files have valid syntax")
    return True


def test_imports():
    """Test if critical modules can be imported."""
    print("\n🔍 Testing critical imports...")
    
    critical_modules = [
        ('flask', 'Flask'),
        ('pandas', 'pandas'),
        ('numpy', 'numpy'),
        ('sklearn', 'scikit-learn'),
        ('dill', 'dill'),
    ]
    
    missing_modules = []
    for module, package_name in critical_modules:
        try:
            __import__(module)
        except ImportError:
            missing_modules.append(package_name)
    
    if missing_modules:
        print(f"  ❌ Missing packages: {', '.join(missing_modules)}")
        print(f"  💡 Run: pip install -r requirements.txt")
        return False
    
    print("  ✅ All critical modules can be imported")
    return True


def test_data_file():
    """Test if the dataset exists."""
    print("\n🔍 Testing dataset...")
    
    data_path = 'src/Notebook/data/loan_approval_dataset.csv'
    
    if not os.path.isfile(data_path):
        print(f"  ⚠️  Dataset not found at {data_path}")
        print("  💡 Place your dataset before training the model")
        return True  # Not critical for deployment if model already trained
    
    print(f"  ✅ Dataset found at {data_path}")
    return True


def test_model_artifacts():
    """Test if model artifacts exist."""
    print("\n🔍 Testing model artifacts...")
    
    model_path = 'artifacts/model.pkl'
    preprocessor_path = 'artifacts/preprocessor.pkl'
    
    if not os.path.isfile(model_path):
        print(f"  ⚠️  Model not found at {model_path}")
        print("  💡 Train the model: python src/Components/data_ingestion.py")
        return False
    
    if not os.path.isfile(preprocessor_path):
        print(f"  ⚠️  Preprocessor not found at {preprocessor_path}")
        print("  💡 Train the model: python src/Components/data_ingestion.py")
        return False
    
    print("  ✅ Model artifacts exist")
    return True


def test_docker_files():
    """Test if Docker configuration is valid."""
    print("\n🔍 Testing Docker configuration...")
    
    dockerfile_path = 'Dockerfile'
    dockerignore_path = '.dockerignore'
    
    if not os.path.isfile(dockerfile_path):
        print(f"  ❌ Dockerfile not found")
        return False
    
    if not os.path.isfile(dockerignore_path):
        print(f"  ⚠️  .dockerignore not found (recommended)")
    
    # Check if Dockerfile has required commands
    with open(dockerfile_path, 'r') as f:
        dockerfile_content = f.read()
        required_commands = ['FROM', 'WORKDIR', 'COPY', 'RUN', 'EXPOSE', 'CMD']
        missing_commands = [cmd for cmd in required_commands if cmd not in dockerfile_content]
        
        if missing_commands:
            print(f"  ❌ Dockerfile missing commands: {', '.join(missing_commands)}")
            return False
    
    print("  ✅ Docker configuration is valid")
    return True


def test_requirements():
    """Test if requirements.txt is properly formatted."""
    print("\n🔍 Testing requirements.txt...")
    
    req_path = 'requirements.txt'
    
    if not os.path.isfile(req_path):
        print(f"  ❌ requirements.txt not found")
        return False
    
    with open(req_path, 'r') as f:
        requirements = f.read()
        
        # Check for version pinning
        lines = [line.strip() for line in requirements.split('\n') if line.strip() and not line.startswith('#')]
        unpinned = [line for line in lines if '==' not in line and not line.startswith('-e')]
        
        if unpinned:
            print(f"  ⚠️  Some packages are not version-pinned: {', '.join(unpinned)}")
            print("  💡 Consider pinning versions for reproducibility")
    
    print("  ✅ requirements.txt exists and is readable")
    return True


def test_gitignore():
    """Test if .gitignore includes important patterns."""
    print("\n🔍 Testing .gitignore...")
    
    gitignore_path = '.gitignore'
    
    if not os.path.isfile(gitignore_path):
        print(f"  ⚠️  .gitignore not found")
        return True  # Not critical
    
    with open(gitignore_path, 'r') as f:
        gitignore_content = f.read()
        
        important_patterns = [
            ('venv', 'virtual environment'),
            ('.env', 'environment variables'),
            ('__pycache__', 'Python cache'),
            ('*.pyc', 'compiled Python files'),
        ]
        
        missing_patterns = []
        for pattern, description in important_patterns:
            if pattern not in gitignore_content:
                missing_patterns.append(f"{pattern} ({description})")
        
        if missing_patterns:
            print(f"  ⚠️  .gitignore missing patterns:")
            for pattern in missing_patterns:
                print(f"    - {pattern}")
    
    print("  ✅ .gitignore is configured")
    return True


def main():
    """Run all tests."""
    print("=" * 60)
    print("🚀 ML Project Deployment Readiness Test")
    print("=" * 60)
    
    tests = [
        test_project_structure,
        test_python_syntax,
        test_imports,
        test_data_file,
        test_model_artifacts,
        test_docker_files,
        test_requirements,
        test_gitignore,
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"  ❌ Test failed with error: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    print("📊 Test Summary")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    print(f"Passed: {passed}/{total}")
    
    if all(results):
        print("\n✅ All tests passed! Project is ready for deployment.")
        return 0
    elif passed >= total - 2:
        print("\n⚠️  Most tests passed. Review warnings before deployment.")
        return 0
    else:
        print("\n❌ Some critical tests failed. Fix issues before deployment.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
