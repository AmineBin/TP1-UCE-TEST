"""Service HTTP de triangulation."""

import urllib.error
import uuid

from flask import Flask, Response, jsonify

from binary import decode_pointset, encode_triangles
from triangulator import create_triangle

app = Flask(__name__)


def fetch_pointset(pointset_id):
    """Récupère les données binaires d'un pointset."""
    raise NotImplementedError("Client PointSetManager non implémenté")


@app.get("/triangulation/<pointset_id>")
def get_triangulation(pointset_id):
    """Récupère un pointset, calcule sa triangulation et la renvoie en binaire."""
    try:
        uuid.UUID(pointset_id)
    except ValueError:
        return jsonify(code=400, message="Identifiant invalide"), 400

    try:
        points = decode_pointset(fetch_pointset(pointset_id))
        triangles = create_triangle(points)
        result = encode_triangles(points, triangles)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return jsonify(code=404, message="PointSet introuvable"), 404
        if error.code == 503:
            return jsonify(code=503, message="Service indisponible"), 503
        return jsonify(code=500, message="Erreur du service externe"), 500
    except urllib.error.URLError:
        return jsonify(code=503, message="Erreur de communication"), 503
    except (ValueError, TypeError):
        return jsonify(code=500, message="Impossible de trianguler le PointSet"), 500

    return Response(result, mimetype="application/octet-stream")
