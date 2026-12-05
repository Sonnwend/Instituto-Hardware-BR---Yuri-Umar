
import logging


def get_logger():
    """
    Configura e retorna o logger da aplicação.
    """

    logger = logging.getLogger("mao_hermana")

    if not logger.handlers:
        handler = logging.StreamHandler()

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    logger.setLevel(logging.INFO)

    return logger


logger = get_logger()
