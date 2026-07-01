# Binance Futures Testnet Trading Bot

## Overview

A Python-based CLI application to place BUY and SELL orders on Binance Futures Testnet.

Supports:
- Market Orders
- Limit Orders
- Logging
- Input Validation
- Error Handling

---

## Project Structure

```
TRADING_BOT/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│
├── cli.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Configure API Keys

Create a `.env` file.

```
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_SECRET_KEY
```

---

## Run Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## Run Limit Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000
```

---

## Features

- Binance Futures Testnet
- CLI Interface
- Logging
- Validation
- Exception Handling
- Clean Code Structure
