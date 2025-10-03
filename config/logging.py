import sys
from pathlib import Path
from loguru import logger
from config.settings import settings

def setup_logging():
    logger.remove()

    logger.add(
        sys.stdout,
        format=settings.log_format,
        level=settings.log_level,
        colorize=True,
        backtrace=True,
        diagnose=True
    )

    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)

    logger.add(
        logs_dir / "bot_{time:YYYY-MM-DD}.log",
        format=settings.log_format,
        level="DEBUG",
        rotation=settings.log_rotation,
        retention=settings.log_retention,
        compression="zip",
        backtrace=True,
        diagnose=True
    )


    logger.add(
        logs_dir / "errors_{time:YYYY-MM-DD}.log",
        format=settings.log_format,
        level="ERROR",
        rotation=settings.log_rotation,
        retention=settings.log_retention,
        compression="zip",
        backtrace=True,
        diagnose=True
    )

    logger.add(
        logs_dir / "api_{time:YYYY-MM-DD}.log",
        format=settings.log_format,
        level="DEBUG",
        rotation=settings.log_rotation,
        retention=settings.log_retention,
        filter=lambda record: "api" in record["extra"],
        compression="zip",
    )

setup_logging()