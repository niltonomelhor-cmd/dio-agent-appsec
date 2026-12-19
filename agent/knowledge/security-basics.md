# Fundamentos de segurança

## Vulnerabilidade, ameaça e risco

| Conceito | O que significa | Exemplo |
| --- | --- | --- |
| Vulnerabilidade | Fraqueza em um componente, processo ou controle de segurança. | Uma configuração concede acesso além do necessário. |
| Ameaça | Evento ou circunstância capaz de causar dano. | Uma conta comprometida pode ser usada para acessar informações restritas. |
| Risco | Possibilidade de dano no cenário analisado, considerando sua probabilidade e seu impacto. | A exposição de dados se torna mais preocupante quando a conta tem acesso amplo e o ambiente carece de controles eficazes. |

Use a exposição, os pré-requisitos e os controles para estimar a probabilidade. Use o valor dos dados, o alcance do efeito e as consequências para as pessoas ou o serviço para estimar o impacto. A estimativa depende do ambiente e das evidências disponíveis. [Glossário NIST sobre risco](https://csrc.nist.gov/glossary/term/risk)

## Confidencialidade, integridade e disponibilidade

- **Confidencialidade** preserva o acesso a informações para pessoas e sistemas autorizados. Um controle de acesso bem configurado protege dados de outros usuários.
- **Integridade** preserva a exatidão e a completude das informações. Permissões de escrita e trilhas de auditoria ajudam a evitar ou identificar alterações indevidas.
- **Disponibilidade** mantém os dados e serviços acessíveis quando necessários. Backups com restauração testada ajudam a recuperar a operação após uma falha.

Considere cada dimensão ao explicar o impacto de um problema. [Glossário NIST sobre segurança da informação](https://csrc.nist.gov/glossary/term/information_security)

## Boas práticas defensivas

- **Entradas e consultas.** Valide tipo, tamanho e formato conforme as regras do domínio. Use parâmetros do driver para enviar valores ao banco de dados e mantenha a estrutura da consulta fixa. [Prevenção de SQL Injection da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- **Acesso e exposição.** Dê a cada conta e serviço apenas as permissões necessárias, confirme as regras de acesso no servidor e exponha somente os serviços que precisam ser acessíveis.
- **Atualizações e configuração.** Mantenha um inventário de versões, aplique correções com um plano de validação e revise a configuração dos componentes expostos.
- **Segredos e evidências.** Proteja credenciais, use valores fictícios em laboratório e oculte tokens, dados pessoais e informações internas ao compartilhar registros.
- **Monitoramento e recuperação.** Registre eventos úteis em logs protegidos e pratique a restauração de backups.
- **Validação.** Revise o caminho corrigido e use testes funcionais locais com dados benignos. Registre o resultado esperado, o observado e o que ficou fora do escopo.

## Como classificar um achado

O catálogo CWE dá nomes e identificadores a fraquezas de software e hardware. Por exemplo, [CWE-89](https://cwe.mitre.org/data/definitions/89.html) descreve a falha em separar dados não confiáveis da estrutura de uma consulta SQL.

O MITRE ATT&CK descreve comportamentos adversários. A técnica [T1190](https://attack.mitre.org/techniques/T1190/) se aplica ao uso de uma fraqueza em uma aplicação acessível pela internet para obter acesso inicial. Em um laboratório offline, a revisão do código pode identificar a fraqueza, e a associação a T1190 dependeria de um cenário distinto que sustente esse comportamento.
