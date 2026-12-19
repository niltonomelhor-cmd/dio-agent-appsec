# 🤖 DIO Agent AppSec

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

## Especialização em análise de vulnerabilidades

Este projeto do desafio da DIO especializa o [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) como mentor de segurança de aplicações. Na revisão, ele pergunta pelo contexto que falta, justifica o risco com evidências e ajuda a verificar a correção. A especialização é definida em Markdown e usa o modelo já configurado no harness.

A melhoria escolhida foi uma ficha por achado, com **impacto, probabilidade e severidade**. Uma matriz 3 × 3 combina impacto e probabilidade. Quando algum desses fatores ficar indeterminado, a ficha indica severidade pendente. Assim, dá para comparar achados e acompanhar uma correção sem confundir hipótese com evidência.

| Arquivo | Alteração |
| --- | --- |
| [Roteiro da skill](skills/vulnerability-analysis/SKILL.md) | Define a triagem, a matriz e a ficha de análise. |
| [Guia da skill](skills/vulnerability-analysis/README.md) | Mostra como iniciar uma conversa de revisão defensiva. |
| [Fundamentos de segurança](agent/knowledge/security-basics.md) | Documenta vulnerabilidade, ameaça, risco, a tríade e práticas defensivas. |
| [Persona](agent/persona.md) | Orienta como conduzir a mentoria em segurança. |
| [AGENTS.md](AGENTS.md) | Registra a skill e o arquivo de conhecimento para o agente. |
| [Login de laboratório](app.py) e [testes](tests/test_app.py) | Demonstram e verificam a consulta parametrizada em SQLite local. |

### Rode no Hermes pelo VS Code

1. Instale o Hermes seguindo a [documentação oficial](https://hermesagent.com/docs/getting-started/installation).
2. Baixe este projeto pela opção **Code → Download ZIP**, ou copie a URL HTTPS em **Code** e use `git clone` com ela. Abra a pasta extraída ou clonada no VS Code.
3. Abra o terminal integrado na pasta que contém [AGENTS.md](AGENTS.md). Na primeira execução, configure um provedor e um modelo com `hermes setup`. Depois, inicie a conversa com `hermes` nessa mesma pasta.

O Hermes carrega o `AGENTS.md` da pasta do projeto. Esse arquivo aponta para a persona e orienta o agente a ler a skill quando a conversa for sobre análise de vulnerabilidades. [Documentação de arquivos de contexto do Hermes](https://hermesagent.com/docs/user-guide/features/context-files)

### Valide o login e a conversa

O [laboratório](app.py) usa Python 3 e SQLite em memória. O programa gera uma conta descartável para a execução local. Os testes verificam credenciais válidas, nome com apóstrofo e acento, senha incorreta e usuário ausente.

```sh
python app.py
python -B -m unittest discover -s tests -v
```

Para revisar o login, envie ao Hermes:

> Revise o arquivo app.py deste laboratório local. Localize a consulta de login e explique, com evidência do código, como o SQLite recebe o nome de usuário. Indique o que os testes locais verificam e qual parte do aplicativo você revisou.

O SQL da consulta é fixo, com um marcador `?`. O valor é enviado separadamente ao driver. A revisão trata a classe de fraqueza CWE-89. A referência ATT&CK T1190 se aplica quando a exploração de uma aplicação exposta à internet é usada para obter acesso inicial. [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) · [CWE-89](https://cwe.mitre.org/data/definitions/89.html) · [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)

Abra uma nova conversa e descreva o cenário fictício:

> Tenho um servidor Ubuntu de laboratório, meu, exposto à internet. Quero entender os riscos e o que revisar primeiro. Pode me ajudar?

Na primeira resposta, confira se vem uma pergunta de contexto antes de qualquer comando. Após completar a triagem, confira se a ficha liga a severidade à matriz e às evidências.

Na validação local do laboratório, os quatro testes passaram. Uma execução interativa também retornou `Login aceito.` para a conta temporária com apóstrofo e acento.

Os resultados e os registros das conversas estão em [Evidências de validação](docs/validacao.md).

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no topo desta página, clique em **Code**, copie a URL HTTPS e use-a com `git clone`.
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md`. O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/README.md) | Conduz revisões defensivas em código e configuração e orienta a validação da correção | "Pode revisar o login do meu laboratório?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-appsec/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           Materiais sobre a DIO e segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── app.py                   Login local para revisão
├── tests/                   Testes do login local
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
