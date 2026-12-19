# Evidências de validação

## Testes locais do login

`python -B -m unittest discover -s tests -v`

| Caso | Resultado |
| --- | --- |
| Usuário conhecido e senha correta | Aceito |
| Nome legítimo com apóstrofo e acento | Aceito |
| Senha incorreta | Recusado |
| Usuário ausente | Recusado |

Os quatro testes passaram também em um clone limpo do repositório público. A revisão estática de [`app.py`](../app.py) confirmou que a consulta é fixa e que o nome do usuário chega ao SQLite como parâmetro.

## Carregamento do contexto no Hermes

No Hermes Agent 1.0.7 para Windows, a execução a partir da raiz carregou as instruções de [AGENTS.md](../AGENTS.md). A ferramenta de leitura abriu a [persona](../agent/persona.md), o [material de segurança](../agent/knowledge/security-basics.md) e o [roteiro da skill](../skills/vulnerability-analysis/SKILL.md). O mesmo teste na pasta acima do projeto ficou sem o contexto da especialização.

## Conversas de validação no Hermes

As imagens são transcrições exportadas de respostas reais do Hermes Agent 1.0.7. Para o teste, o Hermes usou uma ponte local compatível com a API da OpenAI para consultar o modelo via Codex CLI. O próprio Hermes carregou o contexto e leu os arquivos solicitados pelo modelo.

No cenário fictício do Ubuntu, a primeira resposta foi uma pergunta sobre os serviços que precisavam estar acessíveis pela internet. O Hermes leu a persona, a skill e os fundamentos antes de responder. A resposta ficou no contexto da conversa, sem comandos.

![Pergunta de contexto sobre um servidor Ubuntu de laboratório](evidencia-ubuntu.png)

Na revisão de `app.py`, o Hermes leu o login e os testes e identificou o SQL fixo com o nome vinculado pelo driver. A primeira resposta registrou a conclusão em parágrafos e deixou de preencher os campos de risco. Após esclarecer a regra na skill, a nova resposta cobriu os campos da ficha em parágrafos e marcou os três níveis como não aplicáveis ao resultado sem evidência de CWE-89.

![Conclusão da revisão do login parametrizado em SQLite](evidencia-app.png)
