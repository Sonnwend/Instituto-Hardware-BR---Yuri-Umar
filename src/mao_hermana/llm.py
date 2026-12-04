
import openai
from openai import OpenAI

from .config import get_config


def generate_response(messages):
    """
    Envia as mensagens para a LLM e retorna sua resposta.
    """

    config = get_config()

    client = OpenAI(
        base_url=config["base_url"],
        api_key=config["api_key"],
        http_client=openai.DefaultHttpxClient(verify=False),
        timeout=config["timeout"],
    )

    response = client.chat.completions.create(
        model=config["model"],
        messages=messages,
        temperature=config["temperature"],
    )

    if not response.choices:
        raise RuntimeError("A LLM não retornou nenhuma resposta.")

    content = response.choices[0].message.content

    if not isinstance(content, str) or not content.strip():
        raise RuntimeError("A LLM retornou uma resposta vazia ou inválida.")

    return content.strip()
