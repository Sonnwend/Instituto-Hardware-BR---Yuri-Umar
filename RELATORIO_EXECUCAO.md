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

A aplicação utiliza uma API compatível com o formato de comunicação do SDK da OpenAI. O acesso ao modelo ocorre por meio de um endpoint institucional.

## 6. Arquitetura e organização do código

O projeto foi dividido em módulos com responsabilidades específicas, buscando facilitar a manutenção, a compreensão e os testes.

### 6.1. app.py

É o ponto de entrada da aplicação.

Utiliza o Gradio para disponibilizar uma interface de conversação. Recebe as mensagens do usuário, encaminha as perguntas ao módulo de análise e apresenta as respostas.

Também contém tratamento de exceções relacionadas à comunicação com a API, incluindo falhas de autenticação, conexão, timeout e erros de status HTTP.

### 6.2. config.py

Responsável por carregar e validar as configurações necessárias para a comunicação com a LLM.

As