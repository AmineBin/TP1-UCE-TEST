"""Encodage et décodage des structures binaires du projet."""

import struct


# Encoder un pointset en binaire
def encode_pointset(points):
    """Encode un ensemble de points au format binaire du projet."""
    if points is None:
        raise TypeError("Le pointset ne peut pas être None")

    data = bytearray(struct.pack("<I", len(points)))
    for point in points:
        try:
            coordinates = tuple(point)
        except TypeError as error:
            raise ValueError("Chaque point doit contenir deux coordonnées") from error
        if len(coordinates) != 2:
            raise ValueError("Chaque point doit contenir deux coordonnées")
        if any(not isinstance(coordinate, (int, float)) for coordinate in coordinates):
            raise TypeError("Les coordonnées doivent être numériques")
        data.extend(struct.pack("<ff", *coordinates))
    return bytes(data)


def decode_pointset(data):
    """Décode un pointset au format binaire du projet."""
    if len(data) < 4:
        raise ValueError("Données trop courtes pour contenir le nombre de points")

    nb_points = struct.unpack("<I", data[:4])[0]
    expected_length = 4 + nb_points * 8

    if len(data) != expected_length:
        raise ValueError(
            "Données de longueur incorrecte pour le nombre de points spécifié"
        )

    points = []
    for i in range(nb_points):
        offset = 4 + i * 8
        x, y = struct.unpack("<ff", data[offset : offset + 8])
        points.append((x, y))

    return points


# Encoder les triangles en binaire
def encode_triangles(points, triangles):
    """Encode les points et leurs triangles au format binaire du projet."""
    data = encode_pointset(points)
    data = bytearray(data)
    data.extend(struct.pack("<I", len(triangles)))
    for triangle in triangles:
        if len(triangle) != 3:
            raise ValueError("Chaque triangle doit avoir exactement 3 sommets")
        if any(
            not isinstance(index, int)
            or isinstance(index, bool)
            or index < 0
            or index >= len(points)
            for index in triangle
        ):
            raise ValueError("Les indices doivent référencer des points existants")
        data.extend(struct.pack("<III", *triangle))
    return bytes(data)


def decode_triangles(data):
    """Décode les points et leurs triangles au format binaire du projet."""
    if len(data) < 4:
        raise ValueError("Données trop courtes pour contenir le nombre de points")

    nb_points = struct.unpack("<I", data[:4])[0]
    points_end = 4 + nb_points * 8

    if len(data) < points_end + 4:
        raise ValueError("Données trop courtes pour contenir le nombre de triangles")

    points = decode_pointset(data[:points_end])
    nb_triangles = struct.unpack("<I", data[points_end : points_end + 4])[0]
    triangles_start = points_end + 4
    expected_length = triangles_start + nb_triangles * 12

    if len(data) != expected_length:
        raise ValueError(
            "Données de longueur incorrecte pour le nombre de triangles spécifié"
        )

    triangles = []
    for i in range(nb_triangles):
        triangle_offset = triangles_start + i * 12
        triangle = struct.unpack("<III", data[triangle_offset : triangle_offset + 12])
        if any(index >= nb_points for index in triangle):
            raise ValueError("Les indices doivent référencer des points existants")
        triangles.append(triangle)

    return points, triangles
