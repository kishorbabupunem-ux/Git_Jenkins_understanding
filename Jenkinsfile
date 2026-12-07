
pipeline {
    agent any

    options {
        timestamps()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Python Setup') {
            steps {
                bat '''
                    "C:\\Users\\kisho\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" --version

                    if not exist .venv (
                        "C:\\Users\\kisho\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m venv .venv
                    )

                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '''
                    .venv\\Scripts\\python.exe -m pip install -r requirements.txt
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Install Playwright') {
            steps {
                bat '''
                    .venv\\Scripts\\python.exe -m playwright install chromium
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Run Pytest') {
            steps {
                bat '''
                    .venv\\Scripts\\python.exe -m pytest tests/ --browser chromium -v --tb=short --junitxml=results.xml
                    if errorlevel 1 exit /b 1
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'results.xml'
            archiveArtifacts allowEmptyArchive: true, artifacts: 'results.xml'
        }
    }
}
