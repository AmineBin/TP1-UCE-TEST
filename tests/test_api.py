"""Tests de l'API HTTP du service de triangulation."""

import struct
import urllib.error
import uuid
from unittest.mock import patch

from app import app, fetch_pointset
from binary import decode_triangles


def create_pointset(points):
    """Sérialisation d'un pointset pour les tests de l'API."""
    data = struct.pack("<I", len(points))
    for x, y in points:
        data += struct.pack("<ff", x, y)
    return data


# Code 200
# Test le cas où la triangulation est créée correctement
@patch("app.fetch_pointset")
def test_triangle_created(mock_fetch):
    """Réponse réussie pour un pointset simulé."""
    points = [(0, 0), (1, 0), (0, 1)]
    mock_fetch.return_value = create_pointset(points)
    client = app.test_client()

    reponse = client.get(f"/triangulation/{uuid.uuid4()}")

    assert reponse.status_code == 200
    assert reponse.headers["Content-Type"] == "application/octet-stream"

    _, triangles = decode_triangles(reponse.data)
    assert len(triangles) == 1


# Code 400
# Test le cas où l'identifiant UUID est invalide
def test_invalid_uuid():
    """Réponse 400 pour un identifiant UUID invalide."""
    client = app.test_client()

    reponse = client.get("/triangulation/unuuidinvalide")

    assert reponse.status_code == 400

    data = reponse.get_json()
    assert "code" in data
    assert isinstance(data["code"], str)
    assert "message" in data


# Code 404
# Test le cas où le pointset n'est pas trouvé
@patch("app.fetch_pointset")
def test_no_pointset(mock_fetch):
    """Réponse 404 lorsque le pointset simulé est introuvable."""
    mock_fetch.side_effect = urllib.error.HTTPError("", 404, "", None, None)
    client = app.test_client()

    reponse = client.get(f"/triangulation/{uuid.uuid4()}")

    assert reponse.status_code == 404

    data = reponse.get_json()
    assert "code" in data
    assert isinstance(data["code"], str)
    assert "message" in data


# Code 500
# Test le cas où le triangle n'est pas créé
@patch("app.fetch_pointset")
def test_triangle_not_created(mock_fetch):
    """Réponse 500 lorsque les points ne peuvent pas être triangulés."""
    points = [(0, 1), (1, 1), (2, 1)]
    mock_fetch.return_value = create_pointset(points)
    client = app.test_client()

    reponse = client.get(f"/triangulation/{uuid.uuid4()}")

    assert reponse.status_code == 500

    data = reponse.get_json()
    assert "code" in data
    assert isinstance(data["code"], str)
    assert "message" in data


# Test le cas où il n'y a pas assez de points
@patch("app.fetch_pointset")
def test_triangle_not_enough_points(mock_fetch):
    """Réponse 500 lorsque le pointset contient trop peu de points."""
    points = [(0, 0), (1, 1)]
    mock_fetch.return_value = create_pointset(points)
    client = app.test_client()

    reponse = client.get(f"/triangulation/{uuid.uuid4()}")

    assert reponse.status_code == 500
    assert reponse.headers["Content-Type"] == "application/json"

    data = reponse.get_json()
    assert "code" in data
    assert isinstance(data["code"], str)
    assert "message" in data


# Test le cas où le pointset est corrompu
@patch("app.fetch_pointset")
def test_triangle_corrupted_pointset(mock_fetch):
    """Réponse 500 lorsque les données binaires sont corrompues."""
    mock_fetch.return_value = b"\x01\x00\x00\x00\x00"
    client = app.test_client()

    reponse = client.get(f"/triangulation/{uuid.uuid4()}")

    assert reponse.status_code == 500

    data = reponse.get_json()
    assert "code" in data
    assert isinstance(data["code"], str)
    assert "message" in data


# Test le cas où le service renvoie une erreur HTTP inattendue
@patch("app.fetch_pointset")
def test_unexpected_http_error_returns_500(mock_fetch):
    """Réponse 500 après une erreur HTTP non gérée spécifiquement."""
    mock_fetch.side_effect = urllib.error.HTTPError("", 500, "", None, None)
    client = app.test_client()

    response = client.get(f"/triangulation/{uuid.uuid4()}")

    assert response.status_code == 500
    assert response.get_json()["code"] == "INTERNAL_ERROR"


# Code 503
@patch("app.fetch_pointset")
def test_triangle_not_available(mock_fetch):
    """Réponse 503 lorsque le service simulé est indisponible."""
    mock_fetch.side_effect = urllib.error.HTTPError("", 503, "", None, None)
    client = app.test_client()

    reponse = client.get(f"/triangulation/{uuid.uuid4()}")

    assert reponse.status_code == 503

    data = reponse.get_json()
    assert "code" in data
    assert isinstance(data["code"], str)
    assert "message" in data


# Test le cas d'une erreur réseau pendant la communication
@patch("app.fetch_pointset")
def test_pointset_manager_network_error(mock_fetch):
    """Réponse 503 après une erreur réseau avec le service simulé."""
    mock_fetch.side_effect = urllib.error.URLError("Connection refused")
    client = app.test_client()

    reponse = client.get(f"/triangulation/{uuid.uuid4()}")

    assert reponse.status_code == 503
    assert reponse.headers["Content-Type"] == "application/json"

    data = reponse.get_json()
    assert "code" in data
    assert isinstance(data["code"], str)
    assert "message" in data


@patch("app.urllib.request.urlopen")
def test_fetch_pointset_returns_response_bytes(mock_urlopen):
    """Le client renvoie les octets reçus du PointSetManager simulé."""
    mock_urlopen.return_value.__enter__.return_value.read.return_value = b"donnees"

    assert fetch_pointset("abc") == b"donnees"


@patch("app.urllib.request.urlopen")
def test_fetch_pointset_uses_pointset_url(mock_urlopen):
    """Le client demande le pointset correspondant à son identifiant."""
    fetch_pointset("abc")

    url = mock_urlopen.call_args[0][0]
    assert url.endswith("/pointset/abc")