# ALU Regex Data Extraction - Bruce Manzi

## Overview
This Python project performs **data extraction and secure validation** using regular expressions (regex).  
It was created as part of a Junior Frontend Developer assignment to process **raw text input** from external sources, extract structured information, and validate it safely.

The program can extract:

- **Email addresses** (including complex formats and subdomains)  
- **Phone numbers** (Rwandan formats: local and international)  
- **Credit card numbers** (masked for security)  
- **Times** (both 12-hour and 24-hour formats)  

Security is a priority: the program ignores malformed or malicious inputs, such as `<script>` tags or SQL injection attempts, and masks sensitive data like credit card numbers.

---

## Features

### 1. Email Extraction
- Detects standard emails: `user@example.com`  
- Detects complex emails: `firstname.lastname@company.co.uk`  
- Ignores malformed emails (`user@@example.com`)

### 2. Phone Number Extraction
- Supports Rwandan formats:
  - `+250 788 123 456`  
  - `0785554433`  
- Ignores invalid numbers

### 3. Credit Card Extraction
- Detects numbers with spaces or dashes: `1234 5678 9012 3456`  
- Masks sensitive information: `**** **** **** 3456`  
- Ignores incomplete or malformed numbers

### 4. Time Extraction
- Supports 24-hour format (`14:30`) and 12-hour format (`2:30 PM`)  
- Ignores invalid times (e.g., `25:00`)

---

## Security Considerations
- Sensitive data such as credit card numbers is **masked** before output  
- Malicious scripts or SQL injection attempts are ignored  
- Regex patterns are optimized to prevent **catastrophic backtracking**  
- Only valid, well-formed inputs are extracted

---

## Getting Started

### Prerequisites
- Python 3.x installed  
- Command-line interface (CLI) or VS Code terminal

### Installation
1. Clone the repository:

```bash
git clone https://github.com/bmanzi-glitch/alu_regex-data-extraction.git
cd alu_regex-data-extraction

