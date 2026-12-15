import pytest
from app import app, calculate_grade


def test_grade_boundaries():
    assert calculate_grade(95) == "A"
    assert calculate_grade(85) == "B"
    assert calculate_grade(75) == "C"
    assert calculate_grade(65) == "D"
    assert calculate_grade(40) == "F"


def test_invalid_score():
    with pytest.raises(ValueError):
        calculate_grade(120)


def test_grade_api():
    client = app.test_client()
    response = client.post("/grade", json={"name": "Ali", "score": 85})
    assert response.status_code == 200
    assert response.get_json()["grade"] == "B"
