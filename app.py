from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

# Banco de dados em memória para simulação do MVP
tarefas = [
    {"id": 1, "titulo": "Conferir carga do caminhão 04", "prioridade": "Crítica", "status": "Em Progresso"},
    {"id": 2, "titulo": "Atualizar planilha de rotas SP-RJ", "prioridade": "Média", "status": "A Fazer"},
]
proximo_id = 3

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>TechFlow Solutions — Gestão de Tarefas</title>
  <style>
    * { box-sizing: border-box; font-family: 'Segoe UI', system-ui, sans-serif; }
    body { background: #0f172a; color: #e2e8f0; margin: 0; padding: 32px 16px; }
    .container { max-width: 900px; margin: 0 auto; }
    h1 { margin: 0 0 4px; font-size: 24px; color: #f8fafc; }
    .sub { color: #94a3b8; margin-bottom: 24px; font-size: 14px; }
    .card { background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 20px; margin-bottom: 20px; }
    form { display: flex; gap: 10px; flex-wrap: wrap; }
    input, select, button { padding: 10px 12px; border-radius: 6px; border: 1px solid #475569; background: #0f172a; color: #f8fafc; font-size: 14px; }
    input[type="text"] { flex: 1; min-width: 220px; }
    button { background: #2563eb; border-color: #2563eb; cursor: pointer; font-weight: 600; }
    button:hover { background: #1d4ed8; }
    .btn-del { background: #dc2626; border-color: #dc2626; padding: 6px 10px; font-size: 12px; }
    .btn-del:hover { background: #b91c1c; }
    .toolbar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
    table { width: 100%; border-collapse: collapse; }
    th, td { text-align: left; padding: 12px 10px; border-bottom: 1px solid #334155; font-size: 14px; }
    th { color: #94a3b8; font-weight: 600; }
    .badge { padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; }
    .prio-Crítica { background: #7f1d1d; color: #fecaca; }
    .prio-Média { background: #78350f; color: #fde68a; }
    .prio-Baixa { background: #1e3a8a; color: #bfdbfe; }
  </style>
</head>
<body>
  <div class="container">
    <h1>TechFlow Solutions — Tarefas Logísticas</h1>
    <div class="sub">Painel ágil para visualização, priorização e atualização em tempo real</div>

    <div class="card">
      <form id="form-tarefa">
        <input type="text" id="titulo" placeholder="Nova tarefa (ex.: Despachar carga urgente)" required>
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
          <label for="filtro" style="font-size:13px; color:#94a3b8; margin-right:6px;">Filtrar prioridade:</label>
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
    async function carregarTarefas() {
      const filtro = document.getElementById('filtro').value;
      const url = filtro ? `/tarefas?prioridade=${encodeURIComponent(filtro)}` : '/tarefas';
      const resp = await fetch(url);
      const dados = await resp.json();
      const tbody = document.getElementById('tabela-tarefas');
      tbody.innerHTML = '';

      if (dados.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" style="text-align:center;color:#94a3b8;">Nenhuma tarefa encontrada.</td></tr>';
        return;
      }

      dados.forEach(t => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td>#${t.id}</td>
          <td>${t.titulo}</td>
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

    document.getElementById('form-tarefa').addEventListener('submit', async (e) => {
      e.preventDefault();
      await fetch('/tarefas', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          titulo: document.getElementById('titulo').value,
          prioridade: document.getElementById('prioridade').value,
          status: document.getElementById('status').value
        })
      });
      document.getElementById('titulo').value = '';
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


if __name__ == "__main__":
    app.run(debug=True)