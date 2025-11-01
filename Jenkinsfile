// Jenkinsfile
pipeline {
  agent any

  environment {
    VENV = '.venv'
    PYTHON = "${env.WORKSPACE}\\${env.VENV}\\Scripts\\python.exe"
  }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Build') {
      steps {
        echo 'Creating venv and installing dependencies...'
        bat """python -m venv ${VENV}
${VENV}\\Scripts\\pip.exe install --upgrade pip
${VENV}\\Scripts\\pip.exe install -r app\\requirements.txt
"""
      }
    }

    stage('Install Test Requirements') {
      steps {
        bat """${VENV}\\Scripts\\pip.exe install -r requirements.txt"""
      }
    }

    stage('Test') {
      steps {
        bat """${VENV}\\Scripts\\pytest.exe -q"""
      }
    }

    stage('Deploy') {
      steps {
        echo 'Deploying to local folder...'
        bat """powershell -ExecutionPolicy Bypass -File scripts\\deploy.ps1 -venvDir ${VENV} -deployDir C:\\devops-mini\\deploy"""
      }
    }

    stage('Log & ML check') {
      steps {
        echo 'Running anomaly detection (optional)...'
        bat """${VENV}\\Scripts\\pip.exe install scikit-learn pandas
${PYTHON} scripts\\anomaly_detect.py
"""
      }
    }
  }

  post {
    success {
      echo 'Pipeline succeeded.'
      bat """${VENV}\\Scripts\\python.exe scripts\\log_to_db.py pipeline success 1.0"""
    }
    failure {
      echo 'Pipeline failed.'
      bat """${VENV}\\Scripts\\python.exe scripts\\log_to_db.py pipeline failure 0.0"""
    }
  }
}
