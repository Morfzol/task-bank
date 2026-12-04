from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_task():
    response = client.post("/tasks", json={
        "title": "Тестовая задача",
        "description": "Описание",
        "hints": [{"text": "Подсказка 1"}]
    })
    assert response.status_code == 201
    assert response.json()["title"] == "Тестовая задача"
    assert "id" in response.json()

def test_get_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_hint():
    # Создаем задачу
    response = client.post("/tasks", json={"title": "Задача 2", "description": "Desc", "hints": [{"text": "Секрет"}]})
    task_id = response.json()["id"]
    
    # Получаем подсказку
    response = client.get(f"/tasks/{task_id}/hint")
    assert response.status_code == 200
    assert response.json()["hint"] == "Секрет"

def test_get_hint_not_found():
    response = client.get("/tasks/invalid_id/hint")
    assert response.status_code == 404