
import pytest

from src.mao_hermana.config import get_config


def test_config_carrega_variaveis(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "teste")
    monkeypatch.setenv("LLM_BASE_URL", "https://exemplo.com/v1")
    monkeypatch.setenv("LLM_MODEL", "modelo-teste")
    monkeypatch.setenv("LLM_TIMEOUT", "60")
    monkeypatch.setenv("LLM_TEMPERATURE", "0.5")

    config = get_config()

    assert config["api_key"] == "teste"
    assert config["base_url"] == "https://exemplo.com/v1"
    assert config["model"] == "modelo-teste"
    assert config["timeout"] == 60
    assert config["temperature"] == 0.5


@pytest.mark.parametrize(
    "variavel",
    ["LLM_API_KEY", "LLM_BASE_URL", "LLM_MODEL"]
)
def test_config_rejeita_variaveis_ausentes(monkeypatch, variavel):
    monkeypatch.delenv(variavel, raising=False)

    with pytest.raises(ValueError):
        get_config()


def test_config_rejeita_timeout_invalido(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "teste")
    monkeypatch.setenv("LLM_BASE_URL", "https://exemplo.com/v1")
    monkeypatch.setenv("LLM_MODEL", "modelo-teste")
    monkeypatch.setenv("LLM_TIMEOUT", "abc")

    with pytest.raises(ValueError):
        get_config()


def test_config_rejeita_timeout_negativo(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "teste")
    monkeypatch.setenv("LLM_BASE_URL", "https://exemplo.com/v1")
    monkeypatch.setenv("LLM_MODEL", "modelo-teste")
    monkeypatch.setenv("LLM_TIMEOUT", "-10")

    with pytest.raises(ValueError, match="timeout"):
        get_config()


def test_config_rejeita_temperatura_fora_do_intervalo(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "teste")
    monkeypatch.setenv("LLM_BASE_URL", "https://exemplo.com/v1")
    monkeypatch.setenv("LLM_MODEL", "modelo-teste")
    monkeypatch.setenv("LLM_TEMPERATURE", "2.5")

    with pytest.raises(ValueError, match="temperatura"):
        get_config()

