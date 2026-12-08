
pipeline {
    agent any

    // Select which test suite to execute
    parameters {
        choice(
            name: 'TEST_SUITE',
            choices: ['regression', 'smoke'],
            description: 'Select Smoke or Regression test suite'
        )
    }

    // Daily Regression execution at 5 AM and 10 AM
    triggers {
        cron('0 5,10 * * *')
    }

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
    }

    stages {

        // 1. Checkout source code from GitHub
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        // 2. Configure Python environment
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

        // 3. Install project dependencies
        stage('Install Dependencies') {
            steps {
                bat '''
                    .venv\\Scripts\\python.exe -m pip install --upgrade pip

                    .venv\\Scripts\\python.exe -m pip install -r requirements.txt

                    if errorlevel 1 exit /b 1
                '''
            }
        }

        // 4. Install Playwright browser
        stage('Install Playwright') {
            steps {
                bat '''
                    .venv\\Scripts\\python.exe -m playwright install chromium

                    if errorlevel 1 exit /b 1
                '''
            }
        }

        // 5. Execute selected test suite
        stage('Run Pytest') {
            steps {
                script {
                    def suite = params.TEST_SUITE ?: 'regression'

                    if (!(suite in ['smoke', 'regression'])) {
                        error("Invalid test suite: ${suite}")
                    }

                    echo "Selected Test Suite: ${suite}"

                    bat """
                        if not exist reports mkdir reports

                        .venv\\Scripts\\python.exe -m pytest tests/ --browser chromium -m ${suite} -v --tb=short --junitxml=reports\\${suite}-results.xml

                        if errorlevel 1 exit /b 1
                    """
                }
            }
        }
    }

    // 6. Publish reports and archive screenshots
    post {
        always {

            // Publish JUnit test results
            junit(
                allowEmptyResults: true,
                testResults: 'reports/*-results.xml'
            )

            // Archive screenshots, HTML reports and Allure results
            archiveArtifacts(
                artifacts: 'screenshots/**/*.png, reports/**/*',
                allowEmptyArchive: true
            )

            echo 'Test execution completed. Reports and available screenshots archived.'
        }
    }
}
