# WEBRECON

**Web Reconnaissance & Connectivity Tool**

WEBRECON is a Python-based command-line tool designed to perform basic website reconnaissance and connectivity checks. It validates URLs, sends HTTP requests, analyzes response status codes, measures response times, and generates individual scan reports.

## Features

- Website URL validation
- HTTP connectivity checks
- HTTP status code classification
- Response time measurement
- Color-coded terminal output
- Persistent scan history using JSON
- Unique scan IDs and timestamps
- Success-rate statistics
- Individual scan report generation
- Automatic creation of the reports directory

## Technologies Used

- Python 3
- Requests
- Colorama
- Argparse
- JSON
- Git and GitHub

## Installation

### Prerequisites

- Python 3
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Geo-programme001/webrecon.git
cd webrecon
```

### 2. Create a virtual environment

**Windows:**

```bash
python -m venv venv
```

**Linux (Parrot OS):**

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

**Windows (Git Bash):**

```bash
source venv/Scripts/activate
```

**Linux (Parrot OS):**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run WEBRECON using Python:

```bash
python main.py https://example.com
```

On Linux, you can also use:

```bash
python3 main.py https://example.com
```

WEBRECON will display the HTTP response status, response time, connection speed and scan statistics.

Individual scan reports are saved in the `reports/` directory, while scan history is stored in `scan_history.json`.

## Project Structure

```text
webrecon/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── reports/
├── scan_history.json
└── venv/
```

The `reports/`, `scan_history.json` and `venv/` entries are generated or maintained locally and are excluded from version control.

## Disclaimer

WEBRECON is intended for educational purposes and authorized security testing only. Only scan websites and systems that you own or have explicit permission to test.

## Author

**3llier**

GitHub: https://github.com/Geo-programme001

## Version

**WEBRECON 1.0.0**