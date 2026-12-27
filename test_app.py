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
    assert "Responsável".encode("utf-8") in resp.data
    assert "Críticas Pendentes".encode("utf-8") in resp.data


def test_listar_tarefas(client):
    resp = client.get("/tarefas")
    assert resp.status_code == 200
    dados = resp.get_json()
    assert isinstance(dados, list)
    assert len(dados) >= 1


def test_filtro_prioridade_critica(client):
    resp = client.get("/tarefas?prioridade=Crítica")
    assert resp.status_code == 200
    dados = resp.get_json()
    assert all(t["prioridade"] == "Crítica" for t in dados)


def test_filtro_prioridade_media(client):
    resp = client.get("/tarefas?prioridade=Média")
    assert resp.status_code == 200
    dados = resp.get_json()
    assert all(t["prioridade"] == "Média" for t in dados)


def test_criar_tarefa_com_responsavel(client):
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
    assert criada["titulo"] == "Despachar pedido urgente"
    assert criada["responsavel"] == "Carlos"
    assert criada["prioridade"] == "Crítica"
    assert criada["status"] == "A Fazer"

    client.delete(f"/tarefas/{criada['id']}")


def test_criar_tarefa_sem_titulo(client):
    resp = client.post("/tarefas", json={"responsavel": "Carlos", "prioridade": "Baixa"})
    assert resp.status_code == 400
    assert "erro" in resp.get_json()


def test_atualizar_tarefa(client):
    criada = client.post(
        "/tarefas",
        json={
            "titulo": "Separar lote 20",
            "responsavel": "Equipe Logística",
            "prioridade": "Média",
            "status": "A Fazer",
        },
    ).get_json()

    resp_put = client.put(
        f"/tarefas/{criada['id']}",
        json={"status": "Concluído", "responsavel": "Carlos"},
    )
    assert resp_put.status_code == 200
    atualizada = resp_put.get_json()
    assert atualizada["status"] == "Concluído"
    assert atualizada["responsavel"] == "Carlos"

    client.delete(f"/tarefas/{criada['id']}")


def test_atualizar_tarefa_inexistente(client):
    resp = client.put("/tarefas/9999", json={"status": "Concluído"})
    assert resp.status_code == 404
    assert "erro" in resp.get_json()


def test_deletar_tarefa_e_inexistente(client):
    criada = client.post(
        "/tarefas",
        json={"titulo": "Tarefa temporária", "responsavel": "Carlos"},
    ).get_json()

    resp_del = client.delete(f"/tarefas/{criada['id']}")
    assert resp_del.status_code == 200

    resp_404 = client.delete("/tarefas/9999")
    assert resp_404.status_code == 404


def test_estatisticas_tarefas(client):
    resp = client.get("/tarefas/stats")
    assert resp.status_code == 200
    dados = resp.get_json()
    assert "total" in dados
    assert "a_fazer" in dados
    assert "em_progresso" in dados
    assert "concluido" in dados
    assert "criticas_pendentes" in dados
    assert dados["total"] == dados["a_fazer"] + dados["em_progresso"] + dados["concluido"]