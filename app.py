
import gradio as gr
import openai

# Conecta a LLM ao Devel
client = openai.OpenAI(
    base_url="https://llm-internal.softex:9001/v1",
    api_key="anything",
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300,
)

# Descrição do Mão Hermana + Instrucões
SYSTEM_PROMPT = """
Você é o Mão Hermana, um assistente linguístico especializado
nas relações entre português brasileiro e espanhol.

Sua função é analisar palavras e expressões nos dois idiomas,
identificando falsos cognatos, cognatos verdadeiros e diferenças
de significado.

REGRAS:

1. Explique o significado das palavras considerando o contexto
   e o uso real nos dois idiomas.

2. Diferencie falsos cognatos de palavras que apenas possuem
   significados diferentes em determinados contextos.

3. Apresente exemplos naturais de utilização em português
   e espanhol.

4. Não invente etimologias, origens históricas ou significados.

5. Não afirme que uma palavra possui significado exclusivamente
   em determinado idioma sem evidência suficiente.

6. Quando houver variação regional, indique-a. Não trate
 automaticamente o espanhol como uma língua uniforme.

7. Se não tiver certeza, admita a incerteza em vez de inventar.

8. Não confunda semelhança gráfica com equivalência semântica.

FORMATO:

- Responda em português brasileiro.
- Seja didático, preciso e objetivo.
- Utilize exemplos quando forem úteis.
- Organize respostas longas em seções.
- Não force uma classificação de falso cognato quando ela
  não for apropriada.
"""

def answer(question, history):
    response = client.chat.completions.create(
        model="qwen3.5:9b-q4_K_M",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
    )

    return response.choices[0].message.content

# Respostas e Erros
def answer(question, history):

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    for item in history[-10:]:
        role = item.get("role")
        content = item.get("content")

        if role in ("user", "assistant") and isinstance(content, str):
            messages.append({
                "role": role,
                "content": content
            })


    messages.append({
        "role": "user",
        "content": question
    })

    try:
        response = client.chat.completions.create(
            model=openai
            messages=messages,
            temperature=0.2,
        )

        result = response.choices[0].message.content

        if not result:
            return "Não consegui gerar uma resposta. Tente novamente."

        return result

    except openai.APITimeoutError:
        return (
            "A solicitação demorou mais que o esperado. "
            "A LLM pode estar sobrecarregada. Tente novamente depois."
        )

    except openai.APIConnectionError:
        return (
            "Não consegui estabelecer conexão com a LLM. "
            "Verifique se o serviço está disponível."
        )

    except openai.APIStatusError as error:
        print(f"Erro da API: {error.status_code} - {error}")
        return (
            "A API da LLM retornou um erro. "
            "Tente novamente mais tarde."
        )

    except Exception as error:
        print(f"Erro inesperado: {repr(error)}")
        return "Ocorreu um erro inesperado ao processar sua pergunta."


# Interfacezinha
gr.ChatInterface(
    fn=answer,
    title="Mão Hermana 🇧🇷 🇦🇷",
    description="Seu assistente de identificação e análise de falsos cognatos entre o português e o espanhol.",
    chatbot=gr.Chatbot(show_label=False),
).launch(
    server_name="0.0.0.0",
    server_port=8080,
    theme=gr.themes.Soft(),
    footer_links=[],
)
