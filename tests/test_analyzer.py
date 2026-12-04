
import pytest

import src.mao_hermana.analyzer as analyzer


def test_analyze_rejeita_pergunta_vazia():
    with pytest.raises(ValueError):
        analyzer.analyze("   ")


def test_analyze_prepara_mensagens(monkeypatch):
    def fake_generate_response(messages):
        assert messages[0]["role"] == "system"
        assert messages[-1]["role"] == "user"
        assert messages[-1]["content"] == "embarazada"

        return "Em espanhol, embarazada significa grávida."

    monkeypatch.setattr(
        analyzer,
        "generate_response",
        fake_generate_response
    )

    result = analyzer.analyze("  embarazada  ")

    assert result == "Em espanhol, embarazada significa grávida."


def test_analyze_rejeita_resposta_vazia(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "generate_response",
        lambda messages: ""
    )

    with pytest.raises(RuntimeError):
        analyzer.analyze("embarazada")
