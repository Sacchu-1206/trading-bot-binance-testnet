# Binance Futures Testnet Trading Bot

## Overview

This project is a simple Python CLI application that places MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M).

The application uses the python-binance library and follows a structured project layout with input validation, logging, and error handling.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command Line Interface (CLI)
- Input validation
- Logging API requests and responses
- Exception handling
- Binance Futures Testnet support

---

## Project Structure

```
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
│
├── cli.py
├── .env
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Go to project directory

```bash
cd trading_bot
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```
API_KEY=YOUR_API_KEY
SECRET_KEY=YOUR_SECRET_KEY
```

---

## Run Examples

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

---

## Logging

Application logs are stored in

```
logs/trading.log
```

The log file contains

- API Requests
- API Responses
- Errors

---

## Assumptions

- Binance Futures Testnet API credentials are available.
- Internet connection is active.
- Python 3.x is installed.