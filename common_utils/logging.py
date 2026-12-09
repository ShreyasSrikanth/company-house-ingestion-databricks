import logging

format = "%(asctime)s %(levelname)s %(message)s"

def get_logger(name, level=logging.INFO):
    """
    Return a logger that prints the message

    name: the parameter containing message
    level: says how important the message is with default being INFO
    """

    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter(format))
        logger.addHandler(handler)

    return logger