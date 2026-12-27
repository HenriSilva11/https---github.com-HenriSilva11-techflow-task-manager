from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

# Banco de dados em memória para simulação do MVP (já com 1 A Fazer, 1 Em Progresso e 1 Concluído)
tarefas = [
    {"id": 1, "titulo": "Conferir carga do caminhão 04", "responsavel": "Carlos", "prioridade": "Crítica", "status": "Em Progresso"},
    {"id": 2, "titulo": "Atualizar planilha de rotas SP-RJ", "responsavel": "Equipe Logística", "prioridade": "Média", "status": "A Fazer"},
    {"id": 3, "titulo": "Validar manifesto de carga Lote 12", "responsavel": "Carlos", "prioridade": "Baixa", "status": "Concluído"},
]
proximo_id = 4

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>TechFlow Logística — Gestão de Tarefas</title>
  <style>
    * { box-sizing: border-box; font-family: 'Segoe UI', system-ui, sans-serif; }
    body {
      background: #faf8f5;
      color: #3e2f26;
      margin: 0;
      padding: 32px 16px;
    }
    .container { max-width: 1020px; margin: 0 auto; }
    header { margin-bottom: 24px; border-bottom: 2px solid #e6dfd5; padding-bottom: 14px; }
    h1 { margin: 0 0 4px; font-size: 26px; color: #5c4033; }
    .sub { color: #7a6658; font-size: 14px; }

    .metrics {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 12px;
      margin-bottom: 20px;
    }
    @media (max-width: 768px) {
      .metrics { grid-template-columns: repeat(2, 1fr); }
    }
    .metric-card {
      background: #ffffff;
      border: 1px solid #e6dfd5;
      border-top: 4px solid #4f6f52;
      border-radius: 8px;
      padding: 14px 16px;
      box-shadow: 0 2px 5px rgba(92, 64, 51, 0.04);
    }
    .metric-card.afazer { border-top-color: #a68a64; }
    .metric-card.prog { border-top-color: #8c6d53; }
    .metric-card.conc { border-top-color: #4f6f52; }
    .metric-card.crit { border-top-color: #9e4736; }
    .metric-label { font-size: 12px; color: #7a6658; font-weight: 600; }
    .metric-value { font-size: 28px; font-weight: 700; color: #5c4033; margin-top: 6px; }
    .metric-card.crit .metric-value { color: #9e4736; }

    .info-box {
      background: #f2f5f0;
      border: 1px solid #d5e0d0;
      border-left: 5px solid #4f6f52;
      border-radius: 8px;
      padding: 14px 18px;
      margin-bottom: 20px;
      font-size: 13.5px;
      line-height: 1.5;
      color: #3a4a3c;
    }
    .info-box strong { color: #2f4531; }

    .card {
      background: #ffffff;
      border: 1px solid #e6dfd5;
      border-radius: 10px;
      padding: 20px;
      margin-bottom: 20px;
      box-shadow: 0 2px 6px rgba(92, 64, 51, 0.04);
    }
    form { display: flex; gap: 10px; flex-wrap: wrap; }
    input, select, button {
      padding: 10px 12px;
      border-radius: 6px;
      border: 1px solid #d2c7b8;
      background: #ffffff;
      color: #3e2f26;
      font-size: 14px;
    }
    input:focus, select:focus { outline: none; border-color: #4f6f52; }
    input[type="text"] { flex: 1; min-width: 190px; }
    button {
      background: #4f6f52;
      border-color: #4f6f52;
      color: #ffffff;
      cursor: pointer;
      font-weight: 600;
    }
    button:hover { background: #3f5a42; }
    .btn-del {
      background: #8c5a44;
      border-color: #8c5a44;
      padding: 6px 10px;
      font-size: 12px;
    }
    .btn-del:hover { background: #704533; }

    .toolbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 14px;
      flex-wrap: wrap;
      gap: 10px;
    }
    .toolbar strong { color: #5c4033; font-size: 16px; }
    table { width: 100%; border-collapse: collapse; }
    th, td {
      text-align: left;
      padding: 12px 10px;
      border-bottom: 1px solid #eee7dd;
      font-size: 14px;
    }
    th { color: #6b4f3a; font-weight: 600; background: #faf8f5; }
    .badge { padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; }
    .prio-Crítica { background: #f8e3de; color: #8c2f1f; }
    .prio-Média { background: #f5ebd6; color: #7a5416; }
    .prio-Baixa { background: #e3ede2; color: #355238; }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>TechFlow Logística</h1>
      <div class="sub">Painel ágil de tarefas, priorização crítica e desempenho da equipe</div>
    </header>

    <div class="metrics">
      <div class="metric-card">
        <div class="metric-label">Total de Tarefas</div>
        <div class="metric-value" id="m-total">0</div>
      </div>
      <div class="metric-card afazer">
        <div class="metric-label">A Fazer</div>
        <div class="metric-value" id="m-afazer">0</div>
      </div>
      <div class="metric-card prog">
        <div class="metric-label">Em Progresso</div>
        <div class="metric-value" id="m-prog">0</div>
      </div>
      <div class="metric-card conc">
        <div class="metric-label">Concluído</div>
        <div class="metric-value" id="m-conc">0</div>
      </div>
      <div class="metric-card crit">
        <div class="metric-label">Críticas Pendentes</div>
        <div class="metric-value" id="m-crit">0</div>
      </div>
    </div>

    <div class="info-box">
      <strong>Informações do Projeto:</strong> Sistema desenvolvido com metodologia ágil <strong>Kanban</strong> (A Fazer, Em Progresso, Concluído) integrado ao GitHub Projects e testes automatizados via <strong>GitHub Actions (pytest)</strong>. A classificação por prioridade (<em>Crítica, Média, Baixa</em>) e a atribuição de <strong>responsável</strong> atendem às necessidades operacionais de expedição e rastreabilidade.
    </div>

    <div class="card">
      <form id="form-tarefa">
        <input type="text" id="titulo" placeholder="Nova tarefa (ex.: Despachar carga urgente)" required>
        <input type="text" id="responsavel" placeholder="Responsável (ex.: Carlos)" required>
        <select id="prioridade">
          <option value="Baixa">Baixa</option>
          <option value="Média" selected>Média</option>
          <option value="Crítica">Crítica</option>
        </select>
        <select id="status">
          <option value="A Fazer" selected>A Fazer</option>
          <option value="Em Progresso">Em Progresso</option>
          <option value="Concluído">Concluído</option>
        </select>
        <button type="submit">+ Adicionar</button>
      </form>
    </div>

    <div class="card">
      <div class="toolbar">
        <strong>Lista de Tarefas</strong>
        <div>
          <label for="filtro" style="font-size:13px; color:#7a6658; margin-right:6px;">Filtrar prioridade:</label>
          <select id="filtro" onchange="carregarTarefas()">
            <option value="">Todas</option>
            <option value="Crítica">Crítica</option>
            <option value="Média">Média</option>
            <option value="Baixa">Baixa</option>
          </select>
        </div>
      </div>

      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Tarefa</th>
            <th>Responsável</th>
            <th>Prioridade</th>
            <th>Status</th>
            <th>Ações</th>
          </tr>
        </thead>
        <tbody id="tabela-tarefas"></tbody>
      </table>
    </div>
  </div>

  <script>
    async function atualizarMetricas() {
      const resp = await fetch('/tarefas');
      const todas = await resp.json();
      document.getElementById('m-total').textContent = todas.length;
      document.getElementById('m-afazer').textContent = todas.filter(t => t.status === 'A Fazer').length;
      document.getElementById('m-prog').textContent = todas.filter(t => t.status === 'Em Progresso').length;
      document.getElementById('m-conc').textContent = todas.filter(t => t.status === 'Concluído').length;
      document.getElementById('m-crit').textContent = todas.filter(t => t.prioridade === 'Crítica' && t.status !== 'Concluído').length;
    }

    async function carregarTarefas() {
      const filtro = document.getElementById('filtro').value;
      const url = filtro ? `/tarefas?prioridade=${encodeURIComponent(filtro)}` : '/tarefas';
      const resp = await fetch(url);
      const dados = await resp.json();
      const tbody = document.getElementById('tabela-tarefas');
      tbody.innerHTML = '';

      if (dados.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;color:#7a6658;">Nenhuma tarefa encontrada.</td></tr>';
      } else {
        dados.forEach(t => {
          const tr = document.createElement('tr');
          tr.innerHTML = `
            <td>#${t.id}</td>
            <td>${t.titulo}</td>
            <td>${t.responsavel || 'Não atribuído'}</td>
            <td><span class="badge prio-${t.prioridade}">${t.prioridade}</span></td>
            <td>
              <select onchange="atualizarStatus(${t.id}, this.value)">
                <option value="A Fazer" ${t.status === 'A Fazer' ? 'selected' : ''}>A Fazer</option>
                <option value="Em Progresso" ${t.status === 'Em Progresso' ? 'selected' : ''}>Em Progresso</option>
                <option value="Concluído" ${t.status === 'Concluído' ? 'selected' : ''}>Concluído</option>
              </select>
            </td>
            <td><button class="btn-del" onclick="deletarTarefa(${t.id})">Excluir</button></td>
          `;
          tbody.appendChild(tr);
        });
      }
      atualizarMetricas();
    }

    document.getElementById('form-tarefa').addEventListener('submit', async (e) => {
      e.preventDefault();
      await fetch('/tarefas', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          titulo: document.getElementById('titulo').value,
          responsavel: document.getElementById('responsavel').value,
          prioridade: document.getElementById('prioridade').value,
          status: document.getElementById('status').value
        })
      });
      document.getElementById('titulo').value = '';
      document.getElementById('responsavel').value = '';
      carregarTarefas();
    });

    async function atualizarStatus(id, status) {
      await fetch(`/tarefas/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status })
      });
      carregarTarefas();
    }

    async function deletarTarefa(id) {
      await fetch(`/tarefas/${id}`, { method: 'DELETE' });
      carregarTarefas();
    }

    carregarTarefas();
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route("/tarefas", methods=["GET"])
def listar_tarefas():
    prioridade = request.args.get("prioridade")
    if prioridade:
        filtradas = [t for t in tarefas if t["prioridade"].lower() == prioridade.lower()]
        return jsonify(filtradas), 200
    return jsonify(tarefas), 200


@app.route("/tarefas", methods=["POST"])
def criar_tarefa():
    global proximo_id
    dados = request.get_json() or {}
    if not dados.get("titulo"):
        return jsonify({"erro": "O campo 'titulo' é obrigatório."}), 400

    nova = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "responsavel": dados.get("responsavel", "Não atribuído"),
        "prioridade": dados.get("prioridade", "Média"),
        "status": dados.get("status", "A Fazer"),
    }
    tarefas.append(nova)
    proximo_id += 1
    return jsonify(nova), 201


@app.route("/tarefas/<int:tarefa_id>", methods=["PUT"])
def atualizar_tarefa(tarefa_id):
    dados = request.get_json() or {}
    for tarefa in tarefas:
        if tarefa["id"] == tarefa_id:
            tarefa["titulo"] = dados.get("titulo", tarefa["titulo"])
            tarefa["responsavel"] = dados.get("responsavel", tarefa["responsavel"])
            tarefa["prioridade"] = dados.get("prioridade", tarefa["prioridade"])
            tarefa["status"] = dados.get("status", tarefa["status"])
            return jsonify(tarefa), 200
    return jsonify({"erro": "Tarefa não encontrada."}), 404


@app.route("/tarefas/<int:tarefa_id>", methods=["DELETE"])
def deletar_tarefa(tarefa_id):
    global tarefas
    inicial = len(tarefas)
    tarefas = [t for t in tarefas if t["id"] != tarefa_id]
    if len(tarefas) == inicial:
        return jsonify({"erro": "Tarefa não encontrada."}), 404
    return jsonify({"mensagem": "Tarefa removida com sucesso."}), 200

@app.route("/tarefas/stats", methods=["GET"])
def estatisticas_tarefas():
    return jsonify({
        "total": len(tarefas),
        "a_fazer": sum(1 for t in tarefas if t["status"] == "A Fazer"),
        "em_progresso": sum(1 for t in tarefas if t["status"] == "Em Progresso"),
        "concluido": sum(1 for t in tarefas if t["status"] == "Concluído"),
        "criticas_pendentes": sum(1 for t in tarefas if t["prioridade"] == "Crítica" and t["status"] != "Concluído"),
    }), 200

if __name__ == "__main__":
    app.run(debug=True)