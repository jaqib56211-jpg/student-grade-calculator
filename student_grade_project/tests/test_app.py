import pytest
from app import app, calculate_grade


@pytest.mark.parametrize("score, expected", [
    (100, "A"),
    (85, "A"),
    (84, "A-"),
    (80, "A-"),
    (79, "B+"),
    (75, "B+"),
    (74, "B"),
    (70, "B"),
    (69, "C+"),
    (65, "C+"),
    (64, "C"),
    (60, "C"),
    (59, "D+"),
    (55, "D+"),
    (54, "D"),
    (50, "D"),
    (49, "F"),
    (0, "F"),
])
def test_grade_boundaries(score, expected):
    assert calculate_grade(score) == expected


@pytest.mark.parametrize("score", [
    120, -1, "85", True, None
])
def test_invalid_score(score):
    with pytest.raises(ValueError):
        calculate_grade(score)


def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Student Grade Calculator" in response.data


def test_grade_api():
    client = app.test_client()
    response = client.post(
        "/grade",
        json={"name": "Ali", "score": 85}
    )
    assert response.status_code == 200
    assert response.get_json()["grade"] == "A"


def test_invalid_grade_api():
    client = app.test_client()
    response = client.post(
        "/grade",
        json={"name": "Ali", "score": 120}
    )
    assert response.status_code == 400
