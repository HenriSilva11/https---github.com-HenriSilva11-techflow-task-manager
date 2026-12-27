![CI - Testes Automatizados](https://github.com/HenriSilva11/techflow-task-manager/actions/workflows/ci.yml/badge.svg)

# TechFlow Logística — Sistema Ágil de Gerenciamento de Tarefas

## 1. Objetivo e Escopo
Este projeto foi desenvolvido pela **TechFlow Solutions** para uma startup de logística que precisa acompanhar o fluxo de trabalho em tempo real, atribuir responsáveis, priorizar tarefas críticas (ex.: rotas urgentes, conferência de carga) e monitorar o desempenho da equipe.

### Funcionalidades Implementadas
- **Painel Web Interativo (`/`):** Interface em tema claro (verde terroso, marrom e branco) com **5 cards de métricas em tempo real** (*Total de Tarefas*, *A Fazer*, *Em Progresso*, *Concluído* e *Críticas Pendentes*).
- **CRUD Completo de Tarefas:** Criar, listar, atualizar status/responsável e remover tarefas.
- **Atribuição de Responsável:** Registro do colaborador ou equipe encarregada de cada entrega.
- **Priorização e Filtros:** Classificação por nível de prioridade (`Baixa`, `Média`, `Crítica`) com filtro dinâmico na tabela e na API.
- **Endpoint de Estatísticas:** Rota dedicada `/tarefas/stats` retornando os indicadores operacionais em JSON.
- **Controle de Qualidade:** Suíte com **10 testes automatizados** (`pytest`) executados automaticamente a cada push/PR via **GitHub Actions**.

## 2. Metodologia Adotada
Foi adotado o framework **Kanban** (integrado ao **GitHub Projects**) para visualização contínua do fluxo de trabalho, utilizando as colunas:
- **A Fazer:** Backlog priorizado da sprint.
- **Em Progresso:** Tarefas atualmente em desenvolvimento.
- **Concluído:** Entregas finalizadas, testadas e integradas à branch principal.

Todas as tarefas foram criadas e rastreadas como **Issues reais** vinculadas ao repositório.

## 3. Como Executar Localmente
```bash
pip install -r requirements.txt
python app.py