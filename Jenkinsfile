
pipeline {
    agent any

    parameters {
        choice(
            name: 'TEST_SUITE',
            choices: ['regression', 'smoke'],
            description: 'Select Smoke or Regression test suite'
        )
    }

    // Run every 10 minutes
    triggers {
        cron('H/10 * * * *')
    }

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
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

    post {
        always {

            // Publish JUnit test results
            junit(
                allowEmptyResults: true,
                testResults: 'reports/*-results.xml'
            )

            // Archive screenshots and reports
            archiveArtifacts(
                artifacts: 'screenshots/**/*.png, reports/**/*',
                allowEmptyArchive: true
            )

            echo 'Test execution completed. Reports archived.'

            // Send email after every build
            script {
                try {
                    emailext(
                        to: 'qa-team@yourcompany.com,dev-team@yourcompany.com',
                        subject: "Jenkins ${env.JOB_NAME} #${env.BUILD_NUMBER} - ${currentBuild.currentResult}",
                        mimeType: 'text/html',
                        body: """
                            <h2>Playwright Automation Execution Report</h2>

                            <p><b>Project:</b> ${env.JOB_NAME}</p>
                            <p><b>Build Number:</b> ${env.BUILD_NUMBER}</p>
                            <p><b>Test Suite:</b> ${params.TEST_SUITE}</p>
                            <p><b>Build Status:</b> ${currentBuild.currentResult}</p>

                            <p><b>Build URL:</b>
                            <a href="${env.BUILD_URL}">${env.BUILD_URL}</a></p>

                            <p>Please check the Jenkins build and test reports.</p>

                            <br>
                            <p>Regards,<br>QA Automation Team</p>
                        """
                    )

                    echo 'Email notification sent.'

                } catch (Exception e) {
                    echo "Email notification failed: ${e.getMessage()}"
                }
            }
        }
    }
}
