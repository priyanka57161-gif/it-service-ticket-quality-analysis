# IT Service Ticket Quality Analysis using Python

## Project Overview

This project analyses IT service ticket data using Python and Pandas to identify data quality issues and generate an audit report.

## Technologies Used

- Python
- Pandas
- CSV

## Key Features

- Total ticket count analysis
- Missing ticket assignment detection
- Duplicate ticket ID validation
- Invalid status identification
- Invalid priority identification
- Negative resolution time detection
- Automated quality report generation

## Sample Audit Results

- Total Tickets: 7
- Missing Assignments: 2
- Duplicate Tickets: 0
- Invalid Status: 0
- Invalid Priority: 0
- Negative Resolution Hours: 0

## Audit Finding

Two tickets have missing assignments. These tickets require owners to be assigned.

## How to Run

1. Install Python.
2. Install Pandas using "pip install pandas".
3. Keep "ticket_data.csv" and "ticket_analysis.py" in the same folder.
4. Run "python ticket_analysis.py".

## Output

The project generates "ticket_quality_report.csv" containing the ticket data and quality issue flag.

## Note

This project uses sample data for demonstration and learning purposes.
