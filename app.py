
import gradio as gr
import openai

from src.mao_hermana.analyzer import analyze
from src.mao_hermana.logger import logger


def answer(question, history):
    if not question or not question.strip():
        return "Por favor, digite uma pergunta."

    try:
        return analyze(question, history)

    except ValueError as error:
        return str(error)

    except openai.APITimeoutError:
        return (
            "A solicitação demorou mais que o esperado. "
            "Tente novamente mais tarde."
        )

    except openai.APIConnectionError:
        return (
            "Não consegui estabelecer conexão com a LLM. "
            "Verifique se o serviço está disponível."
        )

    except openai.AuthenticationError:
        return (
            "Falha na autenticação. "
            "Verifique as credenciais configuradas."
        )

    except openai.APIStatusError as error:
        logger.error(
            "A API retornou um erro HTTP: %s",
            error.status_code
        )
        return "A API retornou um erro. Tente novamente mais tarde."

    except Exception:
        logger.error("Erro inesperado ao processar a pergunta.")
        return "Ocorreu um erro inesperado ao processar sua pergunta."


gr.ChatInterface(
    fn=answer,
    title="Mão Hermana 🇧🇷 🇦🇷",
    description=(
        "Seu assistente de identificação e análise de falsos "
        "cognatos entre o português e o espanhol."
    ),
    chatbot=gr.Chatbot(show_label=False),
).launch(
    server_name="0.0.0.0",
    server_port=8080,
    theme=gr.themes.Soft(),
    footer_links=[],
)
