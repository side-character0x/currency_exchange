# Currency Exchange Rate Tracker CLI

A lightweight Python command-line application that retrieves real-time exchange rates from an online API, extracts selected currencies, and stores historical exchange rate records in a CSV file for future reference and analysis.

## Features

* Fetches live exchange rates from a public currency exchange API
* Supports custom base currency input
* Extracts selected currencies:

  * EUR
  * GBP
  * JPY
  * NPR
* Converts Unix timestamps into human-readable dates
* Automatically creates a CSV file on first execution
* Appends new exchange rate records without overwriting previous data
* Displays fetched exchange rates in the terminal

## Project Structure

```
exchange_rate_tracker/
│
├── main.py
├── exchange.csv          # Generated automatically
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/exchange-rate-tracker.git
cd exchange-rate-tracker
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

Example:

```
Enter the base currency:
USD
```

The program will:

1. Request the latest exchange rates.
2. Extract the configured currencies.
3. Convert the API timestamp into a readable date.
4. Save the result to `exchange.csv`.
5. Display the collected data in the terminal.

## Example Output

```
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

| date       | base |  EUR |  GBP |    JPY |    NPR |
| ---------- | ---- | ---: | ---: | -----: | -----: |
| 2026-07-15 | USD  | 0.85 | 0.73 | 161.42 | 139.84 |
| 2026-07-16 | USD  | 0.84 | 0.72 | 162.10 | 140.12 |

## Technologies Used

* Python 3
* Requests
* CSV (Standard Library)
* Datetime (Standard Library)

## Current Limitations

This project is intended as a beginner automation project and currently has a few limitations:

* Basic API validation only
* Limited currency selection
* No retry mechanism for failed requests
* No configuration file for selecting currencies
* Stores data locally in CSV format only

## Future Improvements

* Support user-defined target currencies
* Improve API error handling
* Add retry logic for network failures
* Export data to Excel
* Visualize historical exchange rate trends
* Add configurable output directory
* Support multiple API providers

## Skills Demonstrated

* REST API integration
* JSON parsing
* Data extraction and transformation
* CSV file generation and appending
* Date and timestamp conversion
* Modular Python programming
* Basic input validation
* File handling

## License

This project is licensed under the MIT License.
