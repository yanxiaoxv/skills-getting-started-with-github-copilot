"""Backend tests for the Mergington High School Activities API.

Structured with the AAA (Arrange-Act-Assert) pattern.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_get_activities_returns_all_activities():
    # Arrange: the in-memory database is seeded with sample activities
    # Act
    response = client.get("/activities")
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "Chess Club" in data
    assert "Programming Class" in data
    assert len(data) >= 9


def test_signup_new_student_succeeds():
    # Arrange
    email = "newstudent@mergington.edu"
    # Act
    response = client.post("/activities/Chess Club/signup", params={"email": email})
    # Assert
    assert response.status_code == 200
    assert email in client.get("/activities").json()["Chess Club"]["participants"]


def test_signup_duplicate_student_is_rejected():
    # Arrange: michael@mergington.edu is already signed up for Chess Club
    email = "michael@mergington.edu"
    # Act
    response = client.post("/activities/Chess Club/signup", params={"email": email})
    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"


def test_signup_unknown_activity_returns_404():
    # Arrange / Act
    response = client.post(
        "/activities/Underwater Basket Weaving/signup",
        params={"email": "someone@mergington.edu"},
    )
    # Assert
    assert response.status_code == 404


def test_unregister_removes_student():
    # Arrange
    email = "leaver@mergington.edu"
    client.post("/activities/Debate Team/signup", params={"email": email})
    # Act
    response = client.request(
        "DELETE", "/activities/Debate Team/signup", params={"email": email}
    )
    # Assert
    assert response.status_code == 200
    assert email not in client.get("/activities").json()["Debate Team"]["participants"]


def test_unregister_student_who_never_signed_up_returns_404():
    # Arrange / Act
    response = client.request(
        "DELETE",
        "/activities/Debate Team/signup",
        params={"email": "ghost@mergington.edu"},
    )
    # Assert
    assert response.status_code == 404

# Backend tests use the AAA (Arrange-Act-Assert) pattern.
