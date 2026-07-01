import logging
import os

os.makedirs("logs", exist_ok=True)

market_logger = logging.getLogger("market")

market_handler = logging.FileHandler("logs/market_order.log")

market_handler.setFormatter(
    logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
)

market_logger.setLevel(logging.INFO)

if not market_logger.handlers:
    market_logger.addHandler(market_handler)


limit_logger = logging.getLogger("limit")

limit_handler = logging.FileHandler("logs/limit_order.log")

limit_handler.setFormatter(
    logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
)

limit_logger.setLevel(logging.INFO)

if not limit_logger.handlers:
    limit_logger.addHandler(limit_handler)