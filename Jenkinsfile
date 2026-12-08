
pipeline {
    agent any

    // Select test suite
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

        // 1. Checkout source code
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        // 2. Python environment setup
        stage('Python Setup') {
            steps {
                bat '''
                    "C:\\Users\\kisho\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" --version

                    if errorlevel 1 exit /b 1

                    if not exist .venv (
                        "C:\\Users\\kisho\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m venv .venv
                    )

                    if errorlevel 1 exit /b 1
                '''
            }
        }

        // 3. Install dependencies
        stage('Install Dependencies') {
            steps {
                bat '''
                    .venv\\Scripts\\python.exe -m pip install --upgrade pip

                    if errorlevel 1 exit /b 1

                    .venv\\Scripts\\python.exe -m pip install -r requirements.txt

                    if errorlevel 1 exit /b 1
                '''
            }
        }

        // 4. Install Playwright Chromium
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
                        if not exist test-results mkdir test-results

                        .venv\\Scripts\\python.exe -m pytest tests/ --browser chromium -m ${suite} -v --tb=short --tracing retain-on-failure --output=test-results --junitxml=reports\\${suite}-results.xml

                        if errorlevel 1 exit /b 1
                    """
                }
            }
        }
    }

    // 6. Post-build actions: execute even if tests fail
    post {
        always {

            script {

                // Create Allure HTML report
                echo 'Generating Allure HTML report...'

                def allureStatus = bat(
                    returnStatus: true,
                    script: '''
                        if not exist reports mkdir reports

                        if exist reports\\allure-report rmdir /s /q reports\\allure-report

                        if exist reports\\allure-report.zip del reports\\allure-report.zip

                        if exist reports\\allure-results (
                            where allure >nul 2>&1

                            if errorlevel 1 (
                                echo Allure Commandline not installed or not available in PATH.
                            ) else (
                                allure generate reports\\allure-results --clean -o reports\\allure-report

                                if not errorlevel 1 (
                                    powershell -NoProfile -ExecutionPolicy Bypass -Command "Compress-Archive -Path 'reports\\allure-report\\*' -DestinationPath 'reports\\allure-report.zip' -Force"
                                )
                            )
                        ) else (
                            echo No Allure results found.
                        )
                    '''
                )

                if (allureStatus != 0) {
                    echo 'Allure report generation failed. Check Allure Commandline configuration.'
                }

                // Package Playwright trace files
                echo 'Packaging Playwright trace files...'

                def traceStatus = bat(
                    returnStatus: true,
                    script: '''
                        if exist reports\\playwright-traces.zip del reports\\playwright-traces.zip

                        if exist test-results (
                            powershell -NoProfile -ExecutionPolicy Bypass -Command "$files = @(Get-ChildItem -Path 'test-results' -Recurse -Filter 'trace.zip' -File); if ($files.Count -gt 0) { Compress-Archive -Path 'test-results\\*' -DestinationPath 'reports\\playwright-traces.zip' -Force; Write-Host 'Playwright trace archive created.' } else { Write-Host 'No Playwright trace files found.' }"
                        ) else (
                            echo No test-results directory found.
                        )
                    '''
                )

                if (traceStatus != 0) {
                    echo 'Playwright trace packaging failed.'
                }
            }

            // Publish JUnit test results
            junit(
                allowEmptyResults: true,
                testResults: 'reports/*-results.xml'
            )

            // Archive screenshots, reports and trace files
            archiveArtifacts(
                artifacts: 'screenshots/**/*.png, reports/**/*, test-results/**/*',
                allowEmptyArchive: true
            )

            echo 'Test execution and report processing completed.'

            // Send email notification
            script {
                try {
                    emailext(
                        to: 'kishornani01@gmail.com,punemkishor01@gmail.com',

                        subject: "Playwright Build #${env.BUILD_NUMBER} - ${currentBuild.currentResult}",

                        mimeType: 'text/html',

                        attachmentsPattern: 'reports/*.zip',

                        body: """
                            <html>
                            <body>
                                <h2>Playwright Automation Execution Report</h2>

                                <p>Hello QA and Development Teams,</p>

                                <p>Jenkins automation execution has completed.</p>

                                <table border="1" cellpadding="8" cellspacing="0">
                                    <tr>
                                        <td><b>Project</b></td>
                                        <td>${env.JOB_NAME}</td>
                                    </tr>
                                    <tr>
                                        <td><b>Build Number</b></td>
                                        <td>${env.BUILD_NUMBER}</td>
                                    </tr>
                                    <tr>
                                        <td><b>Test Suite</b></td>
                                        <td>${params.TEST_SUITE}</td>
                                    </tr>
                                    <tr>
                                        <td><b>Build Status</b></td>
                                        <td>${currentBuild.currentResult}</td>
                                    </tr>
                                </table>

                                <h3>Reports</h3>

                                <ul>
                                    <li>Allure HTML Report: See attached allure-report.zip</li>
                                    <li>Playwright Trace Files: See attached playwright-traces.zip</li>
                                    <li>Screenshots and other reports: Available in Jenkins artifacts.</li>
                                </ul>

                                <p>
                                    <b>Jenkins Build URL:</b>
                                    <a href="${env.BUILD_URL}">${env.BUILD_URL}</a>
                                </p>

                                <p>Please review the reports and investigate any failed test cases.</p>

                                <br/>

                                Regards,<br/>
                                QA Automation Team
                            </body>
                            </html>
                        """
                    )

                    echo 'Email notification submitted to Jenkins Email Extension.'

                } catch (Exception e) {
                    echo "Email notification failed: ${e.getMessage()}"
                }
            }
        }
    }
}
