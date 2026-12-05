
import os
from dotenv import load_dotenv


import os
from dotenv import load_dotenv

load_dotenv()

def get_config():
    """
    Carrega e valida as configurações necessárias
    para acessar a LLM.
    """

    try:
        timeout = int(os.getenv("LLM_TIMEOUT", "300"))
        temperature = float(os.getenv("LLM_TEMPERATURE", "0.2"))
    except ValueError:
        raise ValueError(
            "Timeout deve ser inteiro e temperatura deve ser numérica."
        )

    config = {
        "api_key": os.getenv("LLM_API_KEY"),
        "base_url": os.getenv("LLM_BASE_URL"),
        "model": os.getenv("LLM_MODEL"),
        "timeout": timeout,
        "temperature": temperature,
    }

    required = ["api_key", "base_url", "model"]

    for key in required:
        if not config[key]:
            raise ValueError(
                f"Configuração obrigatória ausente: {key}"
            )

    if timeout <= 0:
        raise ValueError(
            "O timeout deve ser maior que zero."
        )

    if not 0.0 <= temperature <= 2.0:
        raise ValueError(
            "A temperatura deve estar entre 0.0 e 2.0."
        )

    return config

