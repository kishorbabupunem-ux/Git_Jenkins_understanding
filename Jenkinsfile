
pipeline {
    agent any

    parameters {
        choice(
            name: 'TEST_SUITE',
            choices: ['regression', 'smoke'],
            description: 'Select the test suite to execute'
        )
    }

    triggers {
        cron('0 5,10 * * *')
    }

    options {
        timestamps()
        disableConcurrentBuilds()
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
                    .venv\\Scripts\\python.exe -m pip install --upgrade pip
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
                    if not exist reports mkdir reports

                    .venv\\Scripts\\python.exe -m pytest tests/ --browser chromium -m %TEST_SUITE% -v --tb=short --junitxml=reports\\%TEST_SUITE%-results.xml

                    if errorlevel 1 exit /b 1
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'reports/*-results.xml'

            archiveArtifacts(
                artifacts: 'screenshots/**/*.png, reports/**/*',
                allowEmptyArchive: true
            )
        }
    }
}
