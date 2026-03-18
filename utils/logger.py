import logging
import os
from datetime import datetime

def setup_logger(name: str = "chat_app") -> logging.Logger:
    """Setup and configure application logger"""
    logger = logging.getLogger(name)

    # Guard: se já tem handlers, retorna o logger existente sem duplicar
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    os.makedirs("logs", exist_ok=True)

    console_handler = logging.StreamHandler()
    file_handler = logging.FileHandler(
        f"logs/chat_errors_{datetime.now().strftime('%Y%m%d')}.log"
    )

    console_handler.setLevel(logging.INFO)
    file_handler.setLevel(logging.ERROR)

    console_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    file_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s\n'
        'File: %(pathname)s\n'
        'Line: %(lineno)d\n'
        'Function: %(funcName)s\n'
        'Stack Trace:\n%(exc_info)s\n'
    )

    console_handler.setFormatter(console_format)
    file_handler.setFormatter(file_format)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger 