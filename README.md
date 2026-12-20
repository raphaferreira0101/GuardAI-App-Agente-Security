# 🛡️ GuardAI — Especialização AppSec para o DIO Agent

> Extensão do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) no Hermes voltada para triagem defensiva de falhas, avaliação de risco e orientação de correção.

Entrega final do Bootcamp Santander Cibersegurança (DIO). Todo o comportamento vem de arquivos Markdown (`SKILL.md`, base de conhecimento e diretrizes de persona), sem retreino de modelo.

## 🎯 Por que essa especialização existe

Em cenários de segurança, responder rápido com um comando pronto costuma ser arriscado: o peso de uma falha muda conforme o ambiente. A proposta aqui é forçar o agente a atuar como revisor defensivo:

1. Coletar contexto (uma pergunta por vez) antes de sugerir comandos;
2. Identificar a falha e a causa raiz (com mapeamento CWE);
3. Descrever o vetor de exploração e a referência no MITRE ATT&CK;
4. Classificar impacto, probabilidade e severidade;
5. Guiar a mitigação e revalidar o cenário;
6. Manter um relatório padronizado entre análises.

Limites operacionais: uso restrito a laboratório ou ativos autorizados, sem geração de ferramentas ofensivas, priorizando leitura no início do diagnóstico.

## 🗂️ Arquivos criados e alterados

| Caminho | Status | Resumo |
|---------|--------|--------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Novo | Roteiro da skill (`name`, `description`, regras e formato de saída) |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Novo | Documentação da skill para leitura humana |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Novo | Fundamentos, tríade CIA, matriz de severidade e práticas defensivas |
| [`agent/persona.md`](agent/persona.md) | Alterado | Diretrizes para consultas de segurança |
| [`AGENTS.md`](AGENTS.md) | Alterado | Linha da skill na tabela, conhecimento listado e limite de escopo |
| [`lab/app.py`](lab/app.py) | Novo | Exemplo de autenticação em memória com SQL Injection |
| [`lab/app_corrigido.py`](lab/app_corrigido.py) | Novo | Versão com consulta parametrizada e hash de senha |
| [`lab/testar_login.py`](lab/testar_login.py) | Novo | Script local para comparar as duas implementações |

Os demais arquivos seguem a estrutura base do DIO Agent.

## ▶️ Execução no Hermes

1. Instale o Hermes conforme a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone o repositório e entre na pasta:

   ```bash
   git clone [https://github.com/SEU-USUARIO/SEU-REPO.git](https://github.com/SEU-USUARIO/SEU-REPO.git)
   cd SEU-REPO
