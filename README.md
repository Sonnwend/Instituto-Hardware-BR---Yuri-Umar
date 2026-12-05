Mão Hermana 🇧🇷🇦🇷

Hola, todo tranqui? O Mão Hermana é um assistente linguístico que utiliza inteligência artificial para analisar palavras e expressões entre o português brasileiro e o espanhol, identificando falsos cognatos, cognatos verdadeiros e diferenças de significado entre os idiomas.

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
Mano-Hermana/
│
├── src/
│   └── mao_hermana/
│       ├── __init__.py
│       ├── analyzer.py
│       ├── config.py
│       ├── llm.py
│       ├── logger.py
│       └── prompt.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_config.py
│   └── test_llm.py
│
├── app.py
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── RELATORIO_EXECUCAO.md
## Responsabilidade dos módulos

"app.py" Inicializa a interface e recebe os prompts.
"analyzer.py" Valida as perguntas, organiza o histórico e coordena a análise.
"config.py" Carrega e valida as configurações para o acesso ao modelo.
"llm.py" Realiza as solicitações ao modelo.
"prompt.py" Define as instruções que orientam o comportamento do modelo.
"tests/" Contém os testes automatizados dos módulos principais.

## 5. Instalação

Clone o repositório:
git clone https://github.com/Sonnwend/Instituto-Hardware-BR---Yuri-Umar.git Mano-Hermana cd Mano-Hermana

Crie e ative um ambiente virtual.

No Windows PowerShell:
python -m venv .venv
.venv\Scripts\Activate.ps1

Instale as dependências:

python -m pip install -r requirements.txt

## 6. Configuração

O projeto utiliza variáveis de ambiente para configurar o acesso à LLM.

Crie um arquivo chamado ".env" na raiz do projeto, utilizando ".env.example" como referência.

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

ACHTUNG!!! NUNCA publique o arquivo .env no GitHub.

 O serviço institucional de LLM está disponível somente no ambiente de rede autorizado, a execução fora de tal ambiente requer um endpoint acessível e credenciais válidas.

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

## 11. Registro de eventos

O projeto utiliza a biblioteca logging do Python para registrar eventos relevantes durante a execução.

Os registros incluem:

Início de solicitações à LLM.
Recebimento de respostas.
Falhas de autenticação.
Problemas de conexão.
Excesso do tempo limite de comunicação.
Respostas vazias ou inválidas.

Os logs auxiliam na identificação de problemas sem registrar deliberadamente o conteúdo das conversas ou as credenciais utilizadas.

## 12. Versões do ambiente

Versões utilizadas durante o desenvolvimento e os testes:

Python: 3.15.0rc3 (experimental)
Gradio: 6.32.0
OpenAI Python SDK: 2.8.1
python-dotenv: 1.2.4
pytest: 9.2.0

As versões das bibliotecas estão especificadas no arquivo requirements.txt para facilitar a reprodução do ambiente.

## 13. Segurança

As credenciais de acesso devem ser fornecidas por variáveis de ambiente e não devem ser incluídas no código-fonte ou no repositório público.

A implementação atual utiliza verify=False no cliente HTTP para contornar particularidades de certificado TLS do ambiente institucional. Isso desativa a verificação do certificado do servidor e, portanto, não deve ser utilizado indiscriminadamente em redes públicas ou aplicações de produção.

O arquivo .gitignore exclui arquivos de configuração local, ambientes virtuais e outros arquivos que não devem integrar o repositório.

## 14. Licença

Projeto desenvolvido para fins acadêmicos.
