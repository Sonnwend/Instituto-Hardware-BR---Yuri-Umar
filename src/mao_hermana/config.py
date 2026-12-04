
import os
from dotenv import load_dotenv

load_dotenv()

def get_config():
    """
    Carrega e valida as configurações necessárias
    para acessar a LLM.
    """

    config = {
        "api_key": os.getenv("LLM_API_KEY"),
        "base_url": os.getenv("LLM_BASE_URL"),
        "model": os.getenv("LLM_MODEL"),
        "timeout": int(os.getenv("LLM_TIMEOUT", "300")),
        "temperature": float(os.getenv("LLM_TEMPERATURE", "0.2")),
    }

    required = ["api_key", "base_url", "model"]

    for key in required:
        if not config[key]:
            raise ValueError(
                f"Configuração obrigatória ausente: {key}"
            )

    return config
