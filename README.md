# IT Service Ticket Quality Analysis using Python

## Project Overview

This project analyzes IT service ticket data using Python and Pandas to identify data quality issues, validate ticket information, and generate an automated quality audit report.

## Technologies Used

- Python
- Pandas
- CSV
- Unit Testing (Unittest)

## Key Features

- Total ticket count analysis
- Missing ticket assignment detection
- Duplicate ticket ID validation
- Invalid status identification
- Invalid priority identification
- Negative resolution hours detection
- Detailed quality issue identification
- Automated CSV audit report generation
- Unit testing for data validation

## Project Structure

it-service-ticket-quality-analysis/
│
├── ticket_analysis.py
├── test_ticket_analysis.py
├── ticket_data.csv
├── ticket_quality_report.csv
├── requirements.txt
└── README.md

## Installation

1. Install Python.
2. Install the required dependency:

pip install -r requirements.txt

## How to Run the Project

Run the following command:

python ticket_analysis.py

The program analyzes the ticket dataset and generates "ticket_quality_report.csv".

How to Run Unit Tests

Execute:

python -m unittest test_ticket_analysis.py

The unit tests validate missing assignments, invalid ticket status, and valid ticket records.

## Sample Audit Results

- Total Tickets: 7
- Missing Assignments: 2
- Duplicate Tickets: 0
- Invalid Status: 0
- Invalid Priority: 0
- Negative Resolution Hours: 0

## Audit Finding

The sample dataset contains two tickets with missing assignments. These records are flagged for corrective action.

## Output

The generated "ticket_quality_report.csv" includes:

- Original ticket information
- Quality issue status
- Detailed descriptions of detected issues

## Note

This project uses sample IT service ticket data for demonstration and learning purposes.
