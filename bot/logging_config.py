import sys
from loguru import logger

def setup_logger():
    #configures logger to output to both console and log file
    #remove default logger
    logger.remove()
    
    # Add console output for a clean CLI experience
    logger.add(sys.stderr, level="INFO")
    
    #file output
    logger.add(
        "trading_bot.log", 
        rotation="5 MB", 
        level="DEBUG", 
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
    )