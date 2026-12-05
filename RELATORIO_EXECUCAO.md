# Relatório de Execução — Mão Hermana

## 1. Apresentação do projeto

O Mão Hermana é uma aplicação desenvolvida em Python que utiliza um modelo de linguagem (LLM) para analisar relações linguísticas entre o português brasileiro e o espanhol.

O objetivo é auxiliar estudantes e falantes dos dois idiomas a identificar falsos cognatos, cognatos verdadeiros e diferenças de significado que dependem do contexto.

A aplicação recebe perguntas em linguagem natural e utiliza uma LLM para produzir explicações acompanhadas de exemplos de utilização.

## 2. Problema identificado

O português e o espanhol apresentam diversas semelhanças lexicais e estruturais. Entretanto, palavras com grafia semelhante podem apresentar significados diferentes nos dois idiomas.

Esse fenômeno pode provocar interpretações equivocadas, especialmente entre estudantes que estão aprendendo uma segunda língua.

Dicionários tradicionais são úteis para consultar significados isolados, mas nem sempre oferecem uma explicação contextualizada e comparativa.

O Mão Hermana foi desenvolvido para explorar a capacidade de modelos de linguagem de interpretar perguntas em linguagem natural e produzir explicações comparativas.

## 3. Público-alvo

O projeto é direcionado principalmente a:

- Estudantes brasileiros de espanhol.
- Estudantes hispanofalantes interessados em português.
- Professores e pessoas interessadas em linguística.
- Falantes que desejam esclarecer dúvidas sobre diferenças lexicais entre os dois idiomas.

## 4. Justificativa para utilização de uma LLM

A utilização de uma LLM foi escolhida porque o problema envolve interpretação semântica e contextual, não apenas comparação de palavras.

Uma mesma palavra pode apresentar significados diferentes dependendo da frase, da situação comunicativa e da variedade regional do idioma.

Uma abordagem baseada exclusivamente em regras fixas ou listas de falsos cognatos teria dificuldade para responder a perguntas abertas e considerar diferentes contextos.

A LLM permite receber perguntas formuladas livremente, interpretar o contexto apresentado e produzir explicações em linguagem natural.

Para orientar esse comportamento, foi elaborado um prompt de sistema com instruções específicas sobre:

- Diferenças semânticas entre português e espanhol.
- Distinção entre falsos cognatos e cognatos verdadeiros.
- Apresentação de exemplos naturais.
- Consideração de variações regionais.
- Evitar afirmações etimológicas sem fundamento.
- Reconhecer situações de incerteza.

## 5. Tecnologias e ferramentas

| Tecnologia | Utilização |
|---|---|
| Python | Desenvolvimento da aplicação. |
| Gradio | Construção da interface de interação. |
| OpenAI Python SDK | Comunicação com a API compatível com o padrão OpenAI. |
| Qwen 3.5 9B Q4_K_M | Modelo de linguagem utilizado no ambiente institucional. |
| python-dotenv | Carregamento de variáveis de ambiente. |
| pytest | Testes automatizados. |
| Git e GitHub | Controle de versão e armazenamento do código. |
| logging | Registro de eventos e erros da aplicação. |

A aplicação utiliza uma API compatível com o formato de comunicação do SDK da OpenAI. O acesso ao modelo ocorre por meio de um endpoint institucional.

## 6. Arquitetura e organização do código

O projeto foi dividido em módulos com responsabilidades específicas, buscando facilitar a manutenção, a compreensão e os testes.

### 6.1. app.py

É o ponto de entrada da aplicação.

Utiliza o Gradio para disponibilizar uma interface de conversação. Recebe as mensagens do usuário, encaminha as perguntas ao módulo de análise e apresenta as respostas.

Também contém tratamento de exceções relacionadas à comunicação com a API, incluindo falhas de autenticação, conexão, timeout e erros de status HTTP.

### 6.2. config.py

Responsável por carregar e validar as configurações necessárias para a comunicação com a LLM.

As configurações são obtidas por meio de variáveis de ambiente, utilizando a biblioteca `python-dotenv`.

São verificadas:

- Presença da chave de API, do endereço da API e do modelo.
- Validade numérica do timeout e da temperatura.
- Timeout obrigatoriamente maior que zero.
- Temperatura dentro do intervalo permitido, de 0.0 a 2.0.

A separação das configurações permite modificar parâmetros de acesso e geração sem alterar a lógica principal da aplicação.

### 6.3. analyzer.py

Responsável por coordenar o processo de análise.

O módulo valida a entrada do usuário, rejeitando perguntas vazias ou inválidas, organiza as mensagens no formato esperado pela API e encaminha a solicitação ao módulo responsável pela comunicação com a LLM.

Também permite utilizar o histórico da conversa como contexto, considerando até as dez mensagens anteriores e preservando apenas mensagens dos papéis de usuário e assistente.

Por fim, verifica se a resposta recebida é válida e contém conteúdo.

### 6.4. llm.py

Responsável pela comunicação efetiva com o modelo de linguagem.

Utiliza o OpenAI Python SDK para enviar mensagens à API e receber as respostas geradas.

O módulo também trata diferentes situações de falha:

- Timeout de comunicação.
- Falhas de conexão.
- Erros de autenticação.
- Erros de status HTTP.
- Ausência de opções na resposta.
- Conteúdo vazio ou inválido.

Os erros são registrados e encaminhados para que a aplicação possa tratá-los adequadamente.

Os parâmetros de acesso, modelo, timeout e temperatura são obtidos por meio do módulo de configuração.

### 6.5. prompt.py

Contém o prompt de sistema responsável por orientar o comportamento linguístico da LLM.

As instruções procuram reduzir respostas imprecisas, evitar etimologias inventadas e incentivar explicações contextualizadas.

O prompt também estabelece que a aplicação deve reconhecer variações regionais e admitir incertezas quando não houver informação suficiente.

A separação desse conteúdo em um módulo próprio permite modificar as instruções sem alterar a implementação da comunicação com a API.

### 6.6. logger.py

Responsável pela configuração do sistema de logs da aplicação.

Utiliza a biblioteca padrão `logging` do Python para registrar eventos relevantes durante a execução, como o início de solicitações, recebimento de respostas e ocorrência de falhas.

Os registros não armazenam deliberadamente o conteúdo das conversas ou as credenciais utilizadas.

## 7. Tratamento de erros e validação

Uma das etapas de desenvolvimento consistiu em melhorar a resistência da aplicação a entradas inválidas, configurações incorretas e falhas de comunicação.

Foram implementadas validações para impedir o processamento de perguntas vazias e configurações obrigatórias ausentes.

Também foram adicionadas verificações para os parâmetros numéricos de configuração, evitando valores inválidos de timeout e temperatura.

Na comunicação com a LLM, foram contempladas situações de falha de autenticação, indisponibilidade de conexão, timeout e respostas sem conteúdo.

A interface apresenta mensagens de erro mais compreensíveis ao usuário, evitando expor diretamente detalhes técnicos desnecessários.

## 8. Testes automatizados

O projeto utiliza `pytest` para verificar o funcionamento dos módulos principais.

Foram desenvolvidos testes para:

- Carregamento correto das configurações.
- Rejeição de variáveis obrigatórias ausentes.
- Rejeição de valores inválidos de timeout.
- Rejeição de temperaturas fora do intervalo permitido.
- Rejeição de perguntas vazias.
- Preparação e organização das mensagens enviadas à LLM.
- Tratamento de respostas vazias ou inválidas.
- Funcionamento da comunicação simulada com o cliente da LLM.

A suíte atual contém **12 casos de teste**, executados com sucesso.

Resultado da última execução:

```text
12 passed
```

Os testes utilizam recursos de simulação (*mocking*) para substituir a comunicação real com a API. Dessa maneira, é possível verificar a lógica dos módulos sem depender da disponibilidade do serviço institucional.

Portanto, os resultados demonstram o funcionamento das partes testadas da aplicação, mas não representam uma validação completa da integração com o endpoint institucional.

## 9. Controle de versão e GitHub

O desenvolvimento foi acompanhado por Git, com armazenamento do código em um repositório público no GitHub.

O controle de versão foi utilizado para registrar a evolução do projeto e organizar as entregas por etapas.

Repositório:

https://github.com/Sonnwend/Instituto-Hardware-BR---Yuri-Umar

Durante o desenvolvimento, foram realizadas as seguintes atividades:

- Criação do repositório e registro da estrutura inicial.
- Criação de commits para documentar alterações.
- Criação de uma branch de desenvolvimento chamada `desenvolvimento`.
- Implementação de melhorias na validação das configurações nessa branch.
- Envio das alterações ao GitHub.
- Abertura e integração de um Pull Request na branch principal.

Também foram utilizadas tags para identificar as etapas de desenvolvimento:

- `p0-basico`: entrega da etapa básica.
- `p0-intermediario`: entrega da etapa intermediária.

A tag `p0-avancado` será utilizada para identificar a versão final da etapa avançada.

## 10. Ambiente de desenvolvimento e dependências

O projeto foi desenvolvido em ambiente virtual Python, utilizando versões específicas das principais bibliotecas.

Versões utilizadas:

| Componente | Versão |
|---|---|
| Python | 3.15.0rc3 |
| Gradio | 6.32.0 |
| OpenAI Python SDK | 2.8.1 |
| python-dotenv | 1.2.4 |
| pytest | 9.2.0 |

As dependências estão declaradas no arquivo `requirements.txt`, com versões fixadas para facilitar a reprodução do ambiente.

O arquivo `.env.example` apresenta um modelo de configuração sem credenciais reais. Cada usuário deve preencher seu próprio arquivo `.env` com os dados de acesso ao serviço de LLM escolhido.

## 11. Segurança e particularidades do ambiente institucional

O serviço institucional de LLM utilizado durante o desenvolvimento está disponível exclusivamente em um ambiente de rede autorizado, como o Devel.

Por esse motivo, sua utilização fora desse ambiente depende de um endpoint acessível e de credenciais válidas.

As credenciais são fornecidas por variáveis de ambiente e não devem ser incluídas no código-fonte ou publicadas no repositório.

A implementação atual também utiliza `verify=False` no cliente HTTP devido às particularidades de certificado TLS do ambiente institucional.

Essa configuração desativa a verificação do certificado do servidor e não deve ser reproduzida indiscriminadamente em aplicações de produção ou em redes públicas.

## 12. Limitações identificadas

Durante o desenvolvimento, foram identificadas algumas limitações:

- A qualidade das análises depende do modelo de linguagem utilizado.
- As respostas podem apresentar imprecisões linguísticas.
- O projeto não utiliza uma base lexical própria ou banco de dados.
- O acesso à LLM depende da disponibilidade do serviço e do ambiente de rede autorizado.
- Os testes automatizados simulam a comunicação com a API e não substituem testes de integração reais.
- A configuração de TLS atual é específica do ambiente institucional.

Essas limitações representam possíveis pontos de melhoria para versões futuras.

## 13. Considerações finais

O desenvolvimento do Mão Hermana permitiu aplicar conceitos de programação em Python, integração com APIs, organização modular, tratamento de exceções, configuração por variáveis de ambiente e controle de versão.

A separação das responsabilidades entre os módulos tornou o código mais organizado e facilitou a criação de testes independentes da disponibilidade da LLM.

Também foram implementados mecanismos de validação, tratamento de falhas e registro de eventos, buscando tornar a aplicação mais previsível e facilitar a identificação de problemas.

Por fim, o projeto demonstra a aplicação de modelos de linguagem a uma tarefa linguística específica, utilizando uma interface conversacional e uma arquitetura que permite futuras extensões.