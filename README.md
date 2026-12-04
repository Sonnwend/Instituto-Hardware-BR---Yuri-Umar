# Mão Hermana 🇧🇷 🇦🇷

O Mão Hermana é um assistente linguístico que utiliza inteligência artificial para analisar palavras e expressões em português brasileiro e o espanhol, identificando falsos cognatos, cognatos verdadeiros e diferenças de significado entre os idiomas.

O projeto foi desenvolvido em Python e utiliza uma LLM acessada por meio de uma API compatível com a OpenAI.

## 1. Objetivo

O projeto busca auxiliar estudantes e falantes de português e espanhol a compreender melhor as relações entre os dois idiomas.

Palavras visualmente ou sonoramente semelhantes nem sempre possuem o mesmo significado. O Mão Hermana utiliza uma LLM para analisar essas diferenças considerando o contexto, os exemplos de uso e as possíveis variações regionais.

## 2. Funcionalidades

- Análise de palavras e expressões em português e espanhol.
- Identificação de falsos cognatos e cognatos verdadeiros.
- Explicação de diferenças semânticas e contextuais.
- Apresentação de exemplos de utilização nos dois idiomas.
- Consideração de variações regionais do espanhol.
- Manutenção do histórico da conversa para contextualizar perguntas anteriores.

## 3. Tecnologias utilizadas

- **Python:** linguagem principal do projeto.
- **Gradio:** interface de interação com o usuário.
- **OpenAI Python SDK:** comunicação com a API compatível com o padrão OpenAI.
- **Qwen 3.5 9B (Q4_K_M):** modelo de linguagem utilizado no ambiente institucional.
- **python-dotenv:** carregamento de variáveis de ambiente.
- **pytest:** execução dos testes automatizados.

## 4. Organização do projeto

```text
Mano-Hermana/
│
├── src/
│   └── mao_hermana/
│       ├── __init__.py
│       ├── analyzer.py
│       ├── config.py
│       ├── llm.py
│       └── prompt.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_config.py
│   └── test_llm.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── RELATORIO_EXECUCAO.md
```

### Responsabilidade dos módulos

| Arquivo | Responsabilidade |
|---|---|
| `app.py` | Inicializa a interface e recebe as perguntas do usuário. |
| `analyzer.py` | Valida as perguntas, organiza o histórico e coordena a análise. |
| `config.py` | Carrega e valida as configurações necessárias para acessar a LLM. |
| `llm.py` | Realiza as solicitações ao modelo de linguagem. |
| `prompt.py` | Define as instruções que orientam o comportamento linguístico da LLM. |
| `tests/` | Contém os testes automatizados dos módulos principais. |

## 5. Instalação

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
cd Mano-Hermana
```

Crie e ative um ambiente virtual.

No Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Instale as dependências:

python -m pip install -r requirements.txt


## 6. Configuração

O projeto utiliza variáveis de ambiente para configurar o acesso à LLM.

Crie um arquivo chamado `.env` na raiz do projeto, utilizando `.env.example` como referência.

Exemplo:

```env
LLM_API_KEY=sua_chave
LLM_BASE_URL=endereco_da_api
LLM_MODEL=qwen3.5:9b-q4_K_M
LLM_TIMEOUT=300
LLM_TEMPERATURE=0.2
```

As variáveis possuem as seguintes funções:

- `LLM_API_KEY`: credencial utilizada na autenticação.
- `LLM_BASE_URL`: endereço da API.
- `LLM_MODEL`: identificação do modelo de linguagem.
- `LLM_TIMEOUT`: tempo máximo de espera pela resposta, em segundos.
- `LLM_TEMPERATURE`: parâmetro que controla a variabilidade das respostas.

**Atenção:** o serviço institucional de LLM está disponível somente no ambiente de rede autorizado, como o Devel. A execução fora desse ambiente depende de um endpoint acessível e de credenciais válidas.

Nunca publique credenciais ou arquivos `.env` no GitHub.

## 7. Execução

Com as dependências instaladas e as variáveis de ambiente configuradas, execute:

"python app.py"

A interface será disponibilizada pelo Gradio. Na configuração atual, o servidor utiliza a porta `8080`.

## 8. Testes

O projeto utiliza pytest para verificar o funcionamento dos módulos principais.

Para executar os testes:

"python -m pytest -v"


Os testes verificam, entre outros aspectos:

- Carregamento e validação das configurações.
- Rejeição de perguntas vazias.
- Organização das mensagens enviadas à LLM.
- Tratamento de respostas vazias ou inválidas.
- Funcionamento da integração simulada com a API.

Os testes automatizados utilizam uma implementação simulada do cliente da LLM, permitindo verificar a lógica do programa sem depender de uma conexão real com o serviço institucional.

## 9. Limitações

- A qualidade das análises depende do modelo de linguagem utilizado.
- As respostas podem apresentar imprecisões linguísticas e devem ser interpretadas criticamente.
- O projeto não utiliza um banco de dados ou uma base lexical própria.
- O acesso à LLM depende da disponibilidade do serviço e do ambiente de rede autorizado.

## 10. Segurança

As credenciais de acesso devem ser fornecidas por variáveis de ambiente e não devem ser incluídas no código-fonte ou no repositório público.

A configuração de comunicação com o serviço institucional possui particularidades de TLS próprias desse ambiente. Ela não deve ser reproduzida automaticamente em aplicações de produção ou em serviços externos.

## 11. Licença

Projeto desenvolvido para fins acadêmicos.