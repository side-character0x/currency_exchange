# Exchange Rate Logger

> Retrieve live currency exchange rates from an online API and automatically build a historical CSV dataset.

## Overview

**Exchange Rate Logger** is a Python command-line application that retrieves the latest exchange rates for a user-selected base currency, extracts selected target currencies, and stores each request as a historical record in a CSV file.

Instead of simply displaying exchange rates, the application creates a growing dataset that can later be used for trend analysis, visualization, or further processing.

---

## Why This Project?

Many public exchange-rate APIs return data in JSON format, requiring additional processing before it becomes useful.

This project demonstrates the complete workflow of:

- Retrieving live data from a REST API
- Parsing JSON responses
- Transforming the data
- Converting timestamps into readable dates
- Persisting historical records in CSV format

---

## Workflow

```text
User Selects Base Currency
            │
            ▼
Request Latest Exchange Rates
            │
            ▼
Receive JSON Response
            │
            ▼
Extract Required Currencies
            │
            ▼
Convert Timestamp
            │
            ▼
Append Record to CSV
            │
            ▼
Display Exchange Rates
```

---

## Features

- Retrieve live exchange rates from an online API
- Support any valid base currency
- Extract selected currencies:
  - EUR
  - GBP
  - JPY
  - NPR
- Convert Unix timestamps into readable dates
- Automatically create a CSV file on first execution
- Append new records without overwriting previous data
- Maintain a historical exchange-rate log
- Simple command-line interface

---

## Technologies Used

- Python 3
- Requests
- CSV (Standard Library)
- Datetime (Standard Library)

---

## Project Structure

```text
exchange-rate-logger/
│
├── main.py
├── requirements.txt
├── README.md
└── exchange.csv      # Generated automatically
```

---

## Architecture

```text
User
 │
 ▼
CLI
 │
 ▼
API Request
 │
 ▼
JSON Response
 │
 ▼
Data Extraction
 │
 ▼
Timestamp Conversion
 │
 ▼
CSV Storage
 │
 ▼
Console Output
```

---

## Installation

Clone the repository.

```bash
git clone https://github.com/<your-username>/exchange-rate-logger.git
```

Move into the project directory.

```bash
cd exchange-rate-logger
```

Install the required packages.

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application.

```bash
python main.py
```

When prompted, enter the base currency.

Example:

```text
Enter the base currency:

USD
```

The application will:

1. Retrieve the latest exchange rates.
2. Extract the configured currencies.
3. Convert the API timestamp into a readable date.
4. Save the record to `exchange.csv`.
5. Display the collected data.

---

## Example Output

```text
{
    'date': '2026-07-15',
    'base': 'USD',
    'EUR': 0.85,
    'GBP': 0.73,
    'JPY': 161.42,
    'NPR': 139.84
}
```

Generated CSV:

```text
date        base    EUR    GBP     JPY      NPR
2026-07-15  USD     0.85   0.73   161.42   139.84
2026-07-16  USD     0.84   0.72   162.10   140.12
```

---

## Design Decisions

- Exchange rates are retrieved from a live REST API.
- Only selected currencies are extracted to keep the output concise.
- Each execution appends a new record instead of replacing previous data.
- Timestamps are converted into human-readable dates before storage.
- CSV is used as a lightweight storage format that can be imported into spreadsheet software or data analysis tools.

---

## Current Limitations

- Supports a fixed list of target currencies
- Basic API validation only
- No retry mechanism for failed requests
- Stores data locally in CSV format
- No graphical visualization of historical data

---

## Future Improvements

- User-defined target currencies
- Improved API error handling
- Retry logic for network failures
- Export to Excel
- Historical trend visualization
- Configurable output directory
- Multiple API providers
- Command-line arguments (`argparse`)
- Unit tests

---

## License

This project is licensed under the MIT License.