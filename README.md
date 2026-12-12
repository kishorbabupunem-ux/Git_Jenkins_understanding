# Git_Jenkins_understanding – Python Playwright Automation

Practical learning and hands-on implementation of Git, GitHub, Jenkins, Python, Playwright, Pytest and AI-powered QA automation.

This project demonstrates a modular automation framework using the Page Object Model (POM), automated test execution, reporting, screenshots, trace collection, chatbot evaluation and CI/CD integration with Jenkins.

## 1. Project Overview

The project includes automated test scenarios for the Test Automation Practice website using Python, Playwright and Pytest, along with an isolated AI chatbot evaluation suite using DeepEval and Ollama.

### Test Automation Practice – Automated Sections

- Data Entry Form
- Dynamic Start/Stop Button
- Dynamic Web Table
- Footer Links
- Form Sections 1–3
- Laptop Links, Broken Links and Visitors
- Mouse Hover
- Pagination Web Table
- Scrolling Dropdown and Mobile Labels
- Shadow DOM
- Price Slider
- Static Book Table
- SVG Elements
- Wikipedia Search
- Alerts, Prompts and New Tab
- Single and Multiple File Upload
- Double Click
- Drag and Drop

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution |
| Page Object Model | Framework architecture |
| Allure | Test reporting |
| Pytest HTML | HTML reporting |
| DeepEval | AI chatbot evaluation |
| Ollama | Local LLM execution |
| Qwen 2.5:3B | Evaluation model |
| Git | Version control |
| GitHub | Source code management |
| Jenkins | CI/CD pipeline |
| Playwright Trace Viewer | Test debugging |

## 3. Project Architecture

```text
Playwright_Automation_Project/
│
├── config/
├── pages/
├── tests/
│   ├── existing_test_files.py
│   └── ai_generated/
│       └── chatbot_evaluation/
│           └── test_chatbot_deepeval.py
│
├── utils/
├── test_data/
├── reports/
├── screenshots/
├── test-results/
│
├── ai_agent_output/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── requirements-ai-chatbot.txt
├── Jenkinsfile
├── .gitignore
└── README.md
```

## 4. Setup – Windows PowerShell

Create the virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

Install the existing project dependencies:

```powershell
pip install -r requirements.txt
```

Install Playwright browsers:

```powershell
playwright install chromium firefox webkit
```

## 5. Test Execution – Playwright

### Run one test

```powershell
pytest tests/test_data_entry_form.py::test_data_entry_form --browser chromium --headed
```

### Run all tests in Chromium

```powershell
pytest tests/ --browser chromium --headed
```

### Run across three browser engines

```powershell
pytest tests/ --browser chromium --browser firefox --browser webkit
```

### Retry and parallel execution

```powershell
pytest tests/ --browser chromium --reruns 2 -n 1 --headed
```

Use `-n 1` while debugging. Increase workers only after the suite is stable.

## 6. Test Reports and Evidence

The existing Pytest configuration supports:

- Pytest HTML report: `reports/pytest-report.html`
- Allure results: `reports/allure-results`
- Trace retention on failure
- Video retention on failure
- Playwright output directory: `test-results`
- Screenshots for passed and failed test calls

### Capture traces and videos for every test

```powershell
pytest tests/ --browser chromium --headed --tracing on --video on --output test-results
```

### Open Playwright Trace Viewer

```powershell
playwright show-trace "path\to\trace.zip"
```

## 7. Allure Reporting

Install Allure Commandline separately.

Generate or view the report:

```powershell
allure serve reports/allure-results
```

---

## 8. AI Chatbot Automation – DeepEval Integration

This integration adds an isolated chatbot evaluation suite using Playwright, DeepEval and Ollama.

### What this adds

New files only:

```text
tests/
└── ai_generated/
    └── chatbot_evaluation/
        └── test_chatbot_deepeval.py

requirements-ai-chatbot.txt
```

### Included evaluation scenarios

- 19 single-turn chatbot test scenarios.
- 5 multi-turn conversation scenarios.
- Answer relevancy evaluation.
- GEval custom evaluation.
- Toxicity checks.
- Bias checks.
- Conversation completeness.
- Turn relevancy.
- Playwright chatbot UI interaction.
- Allure evidence and reporting.

### Technology

| Component | Configuration |
|---|---|
| Browser automation | Playwright |
| Test framework | Pytest |
| Evaluation framework | DeepEval |
| Local LLM | Ollama |
| Model | qwen2.5:3b |
| Ollama API | http://localhost:11434 |
| Chatbot URL | http://localhost:5500/ |

### Safety – Existing project protection

This integration contains only new files.

It does not replace or modify:

- `conftest.py`
- `pytest.ini`
- `requirements.txt`
- `Jenkinsfile`
- Existing page objects
- Existing test cases
- Existing framework configuration

Do not copy `.env.local` from the uploaded archive. It contains a credential. Keep secrets out of source control and rotate the credential if it was exposed outside its intended secure location.

### Install additional dependencies

Run these commands from the project root:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-ai-chatbot.txt

.venv\Scripts\python.exe -m playwright install chromium
```

### Configure Ollama

Ensure Ollama is running and the model is available:

```powershell
ollama pull qwen2.5:3b
```

### Configure environment variables

Set these variables in the same PowerShell session:

```powershell
$env:CHATBOT_APP_URL = "http://localhost:5500/"
$env:OLLAMA_MODEL_NAME = "qwen2.5:3b"
$env:OLLAMA_BASE_URL = "http://localhost:11434"
$env:HEADLESS = "false"
```

### Run chatbot evaluation tests

Run the complete new chatbot evaluation suite:

```powershell
.venv\Scripts\python.exe -m pytest tests/ai_generated/chatbot_evaluation/ -v --alluredir=allure-results
```

Run only single-turn tests:

```powershell
.venv\Scripts\python.exe -m pytest tests/ai_generated/chatbot_evaluation/ -k single_turn -v --alluredir=allure-results
```

Run only multi-turn tests:

```powershell
.venv\Scripts\python.exe -m pytest tests/ai_generated/chatbot_evaluation/ -k multi_turn -v --alluredir=allure-results
```

### Generate the chatbot Allure report

Use your existing Allure Commandline installation:

```powershell
allure serve allure-results
```

### Important chatbot integration notes

1. The supplied suite targets a chatbot at `http://localhost:5500/` by default. Start that chatbot before running tests, or configure `CHATBOT_APP_URL`.
2. The suite expects these chatbot UI selectors by default:
   - `#messageInput`
   - `.send-btn`
   - `.message-body .bubble`
   - `.typing`
   - Optional: `#newChatBtn`
3. Override selectors with environment variables if your chatbot UI differs.
4. The suite directly creates its own Playwright browser and context. It does not use or change existing project page objects or fixtures.
5. The source calls `assert_test()` and then measures its single-turn metrics again to attach evidence. This may execute LLM evaluations twice per single-turn case and increase execution time.
6. Use `-k single_turn` or `-k multi_turn` for selecting scenarios. The commented `-m "not multi_turn"` command does not define a Pytest marker.
7. This suite was syntax-checked but not executed against the local chatbot, Ollama instance or installed DeepEval version.

---

## 9. Git and GitHub

This project covers practical Git and GitHub operations:

- Initialize repositories
- Add and commit files
- Push and pull changes
- Branch creation and management
- Merge and conflict resolution
- Pull requests
- `.gitignore` configuration
- Remote repository management

Common commands:

```powershell
git status
git add .
git commit -m "Update automation framework"
git push origin main
git pull origin main
```

## 10. Jenkins CI/CD Integration

The project includes a Jenkins Pipeline for automated execution.

### Pipeline activities

1. Checkout source code from GitHub.
2. Configure Python virtual environment.
3. Install project dependencies.
4. Install Playwright browsers.
5. Execute the selected Pytest suite.
6. Publish JUnit test results.
7. Archive screenshots and reports.
8. Generate Allure HTML reports when configured.
9. Collect Playwright traces.
10. Send email notifications.

### Jenkins test suite selection

- Smoke Testing
- Regression Testing

### Jenkins reports and artifacts

- JUnit XML reports
- Pytest HTML reports
- Allure results and HTML reports
- Screenshots
- Playwright trace files
- Execution logs

**Note:** The chatbot evaluation dependencies are maintained separately in `requirements-ai-chatbot.txt`. They are not automatically installed by the existing Jenkins pipeline.

## 11. Important Implementation Notes

1. File upload cases use sample files from `test_data/uploads`.
2. The Shadow DOM test validates text and checkbox interactions. A portable file-upload scenario can be added separately if needed.
3. Dynamic table assertions validate the presence and units of values instead of hard-coding changing CPU and memory readings.
4. Website DOM selectors should be reviewed if the application changes.
5. Browser selection, retries and worker count are controlled through Pytest command-line options.
6. The chatbot evaluation suite runs independently from the existing UI automation suite.

## 12. Project Objectives

The objective is to build a maintainable Python Playwright automation framework and understand the complete QA automation lifecycle, including:

- Functional UI automation
- Cross-browser testing
- Test framework architecture
- AI chatbot testing and evaluation
- LLM response quality evaluation
- Test execution and reporting
- Screenshot and trace-based debugging
- Git and GitHub version control
- Jenkins CI/CD integration
- Automated test execution and reporting

---

**Repository:** Git_Jenkins_understanding

**Framework:** Python + Playwright + Pytest + POM

**AI Testing:** DeepEval + Ollama + Qwen 2.5:3B

**CI/CD:** Jenkins + GitHub