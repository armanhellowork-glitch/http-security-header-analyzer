# HTTP Security Header Analyzer

A Python-based cybersecurity tool that analyzes HTTP response headers of a website and evaluates its security configuration.

## Features

- Fetches HTTP response headers.
- Checks for important security headers.
- Identifies missing security headers.
- Calculates a security score in percentage.
- Displays header descriptions and values.
- Supports HTTP and HTTPS URLs.
- Automatically normalizes website URLs.

## Security Headers Checked

1. Content-Security-Policy
2. Strict-Transport-Security
3. X-Frame-Options
4. X-Content-Type-Options
5. Referrer-Policy

## Technologies Used

- Python
- Requests library
- urllib.parse

## Installation

Clone the repository:

```bash
git clone https://github.com/armanhellowork-glitch/http-security-header-analyzer.git
```

Navigate into the project:

```bash
cd http-security-header-analyzer
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the analyzer:

```bash
python analyzer.py
```

Enter a website URL when prompted.

Example:

```text
Enter website URL: https://github.com
```

## Example Results

The analyzer displays:

- HTTP response status
- Final URL
- HTTP response headers
- Security header assessment
- Overall security score

Example:

```text
Security Score: 100%
Headers present: 5/5
```

## Project Structure

```text
http-security-header-analyzer/
│
├── .venv/
├── analyzer.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Disclaimer

This tool is intended for educational purposes and authorized security assessments. Only analyze websites you are permitted to test.