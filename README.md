# Binance Futures Testnet Trading Bot

## Overview

A Python CLI application for placing Market and Limit orders on Binance Futures Testnet (USDT-M). The project is designed with a modular structure, input validation, logging, and error handling to provide a clean and reusable trading bot implementation.

---

## Features

* Place MARKET orders
* Place LIMIT orders
* Support BUY and SELL order sides
* Command-line interface using argparse
* Input validation
* Logging of requests, responses, and errors
* Error handling for invalid inputs and API issues
* Modular project structure

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env
```

---

## Requirements

* Python 3.12+
* Binance Futures Testnet Account
* Binance API Credentials
* Internet Connection

---

## Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd trading_bot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory:

```text
API_KEY=your_api_key
PRIVATE_KEY_PATH=path_to_private_key
```

---

## Usage

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

---

## Validation

The application validates:

* Order side (BUY / SELL)
* Order type (MARKET / LIMIT)
* Quantity > 0
* Price > 0 for LIMIT orders

---

## Logging

Logs are stored in:

```text
logs/trading.log
```

The log file records:

* API requests
* API responses
* Validation events
* Errors and exceptions

---

## Error Handling

The application handles:

* Invalid user input
* Missing parameters
* Invalid order types
* Invalid order sides
* API-related exceptions
* Network-related exceptions

---

## Assumptions

* Binance Futures Testnet account is active.
* RSA API credentials are configured.
* Sufficient testnet balance is available.
* User has completed Binance account verification.

---

## Project Status

### Completed

* Project structure implementation
* CLI argument parsing using argparse
* Input validation
* Logging configuration
* Environment variable management
* Binance API connectivity verification
* RSA private key validation
* Documentation and setup instructions

### Pending

* Final end-to-end MARKET and LIMIT order execution testing on Binance Futures Testnet.

### Reason

During development, Binance account verification was still under review. As a result, final API authorization required for live testnet order execution could not be completed within the assignment timeline.

The application structure, validation, logging, CLI workflow, and Binance connectivity setup have been implemented and verified.

---

## Author

Ranika Joshi
