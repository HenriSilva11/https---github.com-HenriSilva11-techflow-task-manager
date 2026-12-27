import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_pagina_inicial(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert "TechFlow Logística".encode("utf-8") in resp.data


def test_listar_tarefas(client):
    resp = client.get("/tarefas")
    assert resp.status_code == 200
    dados = resp.get_json()
    assert isinstance(dados, list)
    assert len(dados) >= 1

def test_deletar_tarefa_inexistente(client):
    resp = client.delete("/tarefas/9999")
    assert resp.status_code == 404

def test_criar_tarefa_sem_titulo(client):
    resp = client.post("/tarefas", json={"responsavel": "Carlos", "prioridade": "Baixa"})
    assert resp.status_code == 400
    assert "erro" in resp.get_json()

def test_criar_atualizar_e_deletar_tarefa(client):
    # Cria com responsável e prioridade Crítica
    resp = client.post(
        "/tarefas",
        json={
            "titulo": "Despachar pedido urgente",
            "responsavel": "Carlos",
            "prioridade": "Crítica",
            "status": "A Fazer",
        },
    )
    assert resp.status_code == 201
    criada = resp.get_json()
    assert criada["responsavel"] == "Carlos"
    assert criada["prioridade"] == "Crítica"

    # Atualiza status para Concluído
    resp_put = client.put(f"/tarefas/{criada['id']}", json={"status": "Concluído"})
    assert resp_put.status_code == 200
    assert resp_put.get_json()["status"] == "Concluído"

    # Remove a tarefa criada para não sujar o estado em memória
    resp_del = client.delete(f"/tarefas/{criada['id']}")
    assert resp_del.status_code == 200


def test_filtro_prioridade_critica(client):
    resp = client.get("/tarefas?prioridade=Crítica")
    assert resp.status_code == 200
    dados = resp.get_json()
    assert all(t["prioridade"] == "Crítica" for t in dados)