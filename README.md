
![CI - Testes Automatizados](https://github.com/HenriSilva11/techflow-task-manager/actions/workflows/ci.yml/badge.svg)

# TechFlow Solutions — Sistema Ágil de Gerenciamento de Tarefas (Logística)

## 1. Objetivo e Escopo
Este projeto foi desenvolvido pela **TechFlow Solutions** para uma startup de logística que precisa acompanhar o fluxo de trabalho em tempo real, priorizar tarefas críticas (ex.: rotas urgentes, conferência de carga) e monitorar o desempenho da equipe.

### Funcionalidades do Escopo Inicial (MVP)
- **CRUD de Tarefas:** Criar, listar, atualizar status e remover tarefas.
- **Priorização:** Classificação por nível de prioridade (`Baixa`, `Média`, `Crítica`).
- **Controle de Qualidade:** Testes automatizados executados a cada push/PR via GitHub Actions.

## 2. Metodologia Adotada
Foi adotado o framework **Kanban** (integrado ao GitHub Projects) para visualização contínua do fluxo de trabalho, utilizando as colunas:
- **A Fazer:** Backlog priorizado da sprint.
- **Em Progresso:** Tarefas atualmente em desenvolvimento.
- **Concluído:** Entregas finalizadas, testadas e integradas à branch principal.

## 3. Como Executar Localmente
```bash
pip install -r requirements.txt
python app.py