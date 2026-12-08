"""Service HTTP de triangulation."""

import os
import urllib.error
import urllib.request
import uuid

from flask import Flask, Response, jsonify

from binary import decode_pointset, encode_triangles
from triangulator import create_triangle

app = Flask(__name__)

POINT_SET_MANAGER_URL = os.environ.get("POINT_SET_MANAGER_URL", "http://localhost:5000")


def fetch_pointset(pointset_id):
    """Récupère les données binaires d'un pointset auprès du PointSetManager."""
    url = f"{POINT_SET_MANAGER_URL}/pointset/{pointset_id}"
    with urllib.request.urlopen(url, timeout=5) as response:
        return response.read()


@app.get("/triangulation/<pointset_id>")
def get_triangulation(pointset_id):
    """Récupère un pointset, calcule sa triangulation et la renvoie en binaire."""
    try:
        uuid.UUID(pointset_id)
    except ValueError:
        return jsonify(code="INVALID_ID", message="Identifiant invalide"), 400

    try:
        points = decode_pointset(fetch_pointset(pointset_id))
        triangles = create_triangle(points)
        result = encode_triangles(points, triangles)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return jsonify(code="NOT_FOUND", message="PointSet introuvable"), 404
        if error.code == 503:
            return (
                jsonify(code="SERVICE_UNAVAILABLE", message="Service indisponible"),
                503,
            )
        return (
            jsonify(code="INTERNAL_ERROR", message="Erreur du service externe"),
            500,
        )
    except urllib.error.URLError:
        return (
            jsonify(code="SERVICE_UNAVAILABLE", message="Erreur de communication"),
            503,
        )
    except (ValueError, TypeError):
        return (
            jsonify(
                code="TRIANGULATION_FAILED",
                message="Impossible de trianguler le PointSet",
            ),
            500,
        )

    return Response(result, mimetype="application/octet-stream")