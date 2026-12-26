import pytest
from app import app, tarefas


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_listar_tarefas(client):
    resp = client.get("/tarefas")
    assert resp.status_code == 200
    assert isinstance(resp.get_json(), list)


def test_criar_e_deletar_tarefa(client):
    resp = client.post("/tarefas", json={"titulo": "Despachar pedido urgente", "prioridade": "Crítica"})
    assert resp.status_code == 201
    criada = resp.get_json()
    assert criada["prioridade"] == "Crítica"

    resp_del = client.delete(f"/tarefas/{criada['id']}")
    assert resp_del.status_code == 200


def test_filtro_prioridade_critica(client):
    resp = client.get("/tarefas?prioridade=Crítica")
    assert resp.status_code == 200
    dados = resp.get_json()
    assert all(t["prioridade"] == "Crítica" for t in dados)