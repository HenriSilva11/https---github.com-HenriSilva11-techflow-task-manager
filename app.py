from flask import Flask, jsonify, request

app = Flask(__name__)

# Banco de dados em memória para simulação do MVP
tarefas = [
    {"id": 1, "titulo": "Conferir carga do caminhão 04", "prioridade": "Crítica", "status": "Em Progresso"},
    {"id": 2, "titulo": "Atualizar planilha de rotas SP-RJ", "prioridade": "Média", "status": "A Fazer"},
]
proximo_id = 3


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