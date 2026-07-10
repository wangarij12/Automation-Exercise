# Automation Exercises

A test automation framework for [Automation Exercises](https://automationexercises.com/) built with **Playwright** and **Python**, following the **Page Object Model (POM)** pattern and powered by **pytest**.

---

## Project Structure

```
automation-exercises/
├── pages/                  # Page Object Model classes
│   └── ...
├── tests/                  # Test files
│   └── results/
│       └── results.html    # HTML test report (generated)
├── utils/
│   ├── data_factory.py     # Test data generation helpers
│   └── locators.py         # Centralized element locators
├── .env                    # Environment variables & secrets (not committed)
├── .env.example            # Template for required environment variables
├── requirements.txt        # Python dependencies
├── setup.sh                # Environment setup script
└── README.md
```

---

## Prerequisites

- Python 3.8+
- Bash (for the setup script)

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/wangarij12/automation-exercises.git
cd automation-exercises
```

### 2. Set up environment variables

Copy the example env file and fill in your values:

```bash
cp .env.example .env
```

Edit `.env` with your credentials and configuration:

```env
BASE_URL=https://automationexercises.com
USERNAME=your_username
PASSWORD=your_password
```

> **Never commit `.env` to version control.** It is listed in `.gitignore`.

### 3. Run the setup script

The setup script will:
- Check for an existing virtual environment and create one if absent
- Install all dependencies from `requirements.txt`
- Install Playwright browsers

```bash
bash setup.sh
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

---

## Running Tests

Run the full test suite:

```bash
run_tests.sh
```

Run a specific test file:

```bash
pytest tests/test_login.py
```

Run tests with verbose output:

```bash
pytest -v
```

Run tests and generate the HTML report:

```bash
pytest --html=tests/results/results.html --self-contained-html
```

---

## Test Results

HTML reports are saved to:

```
tests/results/results.html
```

Open the file in any browser to view a detailed breakdown of test outcomes, including passed, failed, and skipped tests.

---

## Architecture

This project follows the **Page Object Model (POM)** pattern to keep tests clean, readable, and maintainable.

### Page Objects (`pages/`)

Each page of the application has a corresponding class that encapsulates its interactions. Tests call methods on these page objects rather than interacting with the browser directly.

### Locators (`utils/locators.py`)

All element selectors are centralized in `locators.py`. This makes it easy to update selectors in one place when the UI changes, without hunting through test files.

### Data Factory (`utils/data_factory.py`)

`data_factory.py` provides helper functions for generating dynamic test data (e.g., random user details, fake addresses). This keeps tests independent and avoids hardcoded data.

---

## Secrets Management

Sensitive values such as credentials and API keys are stored in a `.env` file at the project root and loaded at runtime using `python-dotenv`. This file is excluded from version control.

---

## Dependencies

All Python dependencies are listed in `requirements.txt`. Key packages include:

| Package | Purpose |
|---|---|
| `playwright` | Browser automation |
| `pytest` | Test runner |
| `pytest-playwright` | Playwright plugin for pytest |
| `pytest-html` | HTML report generation |
| `python-dotenv` | Loading `.env` secrets |
| `faker` | Test data generation |

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request
