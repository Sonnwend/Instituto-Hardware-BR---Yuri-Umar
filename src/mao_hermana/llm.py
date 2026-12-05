
import openai
from openai import OpenAI

from .config import get_config
from .logger import logger


import openai
from openai import OpenAI

from .config import get_config
from .logger import logger


def generate_response(messages):
    """
    Envia as mensagens para a LLM e retorna sua resposta.
    """

    config = get_config()

    logger.info("Iniciando solicitação à LLM.")

    client = OpenAI(
        base_url=config["base_url"],
        api_key=config["api_key"],
        http_client=openai.DefaultHttpxClient(verify=False),
        timeout=config["timeout"],
    )

    try:
        response = client.chat.completions.create(
            model=config["model"],
            messages=messages,
            temperature=config["temperature"],
        )

        logger.info("Resposta recebida da LLM.")

    except openai.APITimeoutError:
        logger.error("Tempo limite excedido na comunicação com a LLM.")
        raise

    except openai.APIConnectionError:
        logger.error("Falha de conexão com a LLM.")
        raise

    except openai.AuthenticationError:
        logger.error("Falha de autenticação na LLM.")
        raise

    except openai.APIStatusError as error:
        logger.error("A API retornou um erro HTTP: %s", error.status_code)
        raise

    if not response.choices:
        logger.error("A LLM retornou uma resposta sem opções.")
        raise RuntimeError("A LLM não retornou nenhuma resposta.")

    content = response.choices[0].message.content

    if not isinstance(content, str) or not content.strip():
        logger.error("A LLM retornou conteúdo vazio ou inválido.")
        raise RuntimeError("A LLM retornou uma resposta vazia ou inválida.")

    return content.strip()
