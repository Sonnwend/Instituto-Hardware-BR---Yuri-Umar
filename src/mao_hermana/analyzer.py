from .prompt import SYSTEM_PROMPT
from .llm import generate_response

def analyze(question, history=None):
    """
    Prepara a solicitação e coordena a análise
    realizada pela LLM.
    """

    # Impede o envio de perguntas vazias.
    if not isinstance(question, str) or not question.strip():
        raise ValueError("A pergunta não pode estar vazia.")

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    # Recupera as mensagens anteriores da conversa.
    if history:
        for item in history[-10:]:
            role = item.get("role")
            content = item.get("content")

            if role in ("user", "assistant") and isinstance(content, str):
                messages.append({
                    "role": role,
                    "content": content
                })

    # Adiciona a pergunta atual.
    messages.append({
        "role": "user",
        "content": question.strip()
    })

    # Solicita a análise à LLM.
    response = generate_response(messages)

    if not isinstance(response, str) or not response.strip():
        raise RuntimeError("A LLM retornou uma resposta vazia ou inválida.")

    return response.strip()
