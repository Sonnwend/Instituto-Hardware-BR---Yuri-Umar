
from types import SimpleNamespace

import pytest

import src.mao_hermana.llm as llm


class FakeOpenAI:
    """Simula o cliente da API."""

    def __init__(self, **kwargs):
        self.chat = SimpleNamespace(
            completions=SimpleNamespace(
                create=self.create
            )
        )

    def create(self, **kwargs):
        return SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(
                        content="Resposta simulada."
                    )
                )
            ]
        )


def preparar_llm_falsa(monkeypatch):
    monkeypatch.setattr(
        llm,
        "get_config",
        lambda: {
            "api_key": "teste",
            "base_url": "https://exemplo.com/v1",
            "model": "modelo-teste",
            "timeout": 60,
            "temperature": 0.2,
        }
    )

    monkeypatch.setattr(llm, "OpenAI", FakeOpenAI)

    monkeypatch.setattr(
        llm.openai,
        "DefaultHttpxClient",
        lambda **kwargs: None
    )


def test_llm_retorna_resposta(monkeypatch):
    preparar_llm_falsa(monkeypatch)

    result = llm.generate_response([
        {"role": "user", "content": "Olá"}
    ])

    assert result == "Resposta simulada."


def test_llm_rejeita_resposta_sem_conteudo(monkeypatch):
    preparar_llm_falsa(monkeypatch)

    class EmptyOpenAI(FakeOpenAI):
        def create(self, **kwargs):
            return SimpleNamespace(choices=[])

    monkeypatch.setattr(llm, "OpenAI", EmptyOpenAI)

    with pytest.raises(RuntimeError):
        llm.generate_response([
            {"role": "user", "content": "Olá"}
        ])
