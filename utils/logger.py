import os

from loguru import logger

os.makedirs("logs", exist_ok=True)

logger.add("logs/ai.log", rotation="10 MB", retention="10 days", level="INFO")

logger.info("Logger initialized")
