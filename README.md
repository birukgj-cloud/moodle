# Moodle Testing Project

## Overview
Comprehensive software testing of Moodle Demo using Selenium WebDriver and Pytest.

## Demo URL
https://school.moodledemo.net

## Credentials
- Student: student / moodle
- Teacher: teacher / moodle
- Admin: manager / moodle
- Parent: parent / moodle

## Setup Instructions

### 1. Install Python 3.8+
Download from https://www.python.org/downloads/

### 2. Install dependencies
```bash
pip install -r requirements.txt
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_login.py -v

# Run smoke tests
pytest tests/ -v -m smoke

# Generate HTML report
pytest tests/ --html=reports/report.html --self-contained-html

# Run with specific browser
pytest tests/ -v --browser=firefox

# Run in headless mode
pytest tests/ -v --headless