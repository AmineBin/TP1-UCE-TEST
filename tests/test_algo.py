"""Tests des fonctions géométriques et de la triangulation."""

import pytest

from triangulator import (
    circumcircle,
    create_triangle,
    is_point_aligned,
    is_point_inside_circle,
    is_point_set_id_empty,
)

# Algo


# -- TEST DU CERCLE --
# Test le cas où le point n'est pas dans le cercle
def test_not_point_inside_circle():
    """Cas où le point est à l'extérieur du cercle."""
    assert not is_point_inside_circle(0, 0, 1, 1, 1)


# Test le cas où le point est dans le cercle
def test_point_inside_circle():
    """Cas où le point est à l'intérieur du cercle."""
    assert is_point_inside_circle(0, 0, 1, 0.5, 0.5)


# Test le cas où le point est sur le bord du cercle
def test_point_exactly_on_circle_boundary():
    """Cas où le point se trouve sur le bord du cercle."""
    assert not is_point_inside_circle(0, 0, 1, 1.0, 0.0)


# Test le cas où le point est dans le cercle avec des coordonnées négatives
def test_point_inside_circle_negative_coords():
    """Cas où les coordonnées du point et du centre sont négatives."""
    assert is_point_inside_circle(-5, -5, 2, -4, -4)


# Test le cas où l'identifiant du point est vide
def test_point_set_id_empty():
    """Cas où l'identifiant du pointset est absent."""
    assert is_point_set_id_empty(None)


# -- TEST ALLIGNEMENT --
# Test le cas où les points ne sont pas alignés
def test_point_not_aligned():
    """Cas où les trois points ne sont pas alignés."""
    assert not is_point_aligned([0, 0], [1, 1], [2, 3])


# Test le cas où les points sont alignés horizontalement
def test_point_aligned_horizontal():
    """Cas où les trois points sont alignés horizontalement."""
    assert is_point_aligned([0, 1], [1, 1], [2, 1])


# Test le cas où les points sont alignés verticalement
def test_point_aligned_vertical():
    """Cas où les trois points sont alignés verticalement."""
    assert is_point_aligned([2, 0], [2, 5], [2, 10])


# Test le cas où les points sont presque alignés avec des nombres flottants
def test_point_almost_aligned_float():
    """Cas de points presque alignés avec des coordonnées flottantes."""
    assert not is_point_aligned([0, 0], [1, 1], [2, 2.0000001])


# -- TEST TRIANGULATION --
# Test le cas où un triangle est créé avec 3 points
def test_triangle_created_3_points():
    """Cas d'une triangulation avec trois points."""
    points = [[0, 0], [1, 1], [2, 3]]
    triangles = create_triangle(points)
    assert len(triangles) == 1


# Test le cas où des triangles sont créés avec 4 points
def test_triangle_created_4_points():
    """Cas d'une triangulation avec quatre points."""
    points = [[0, 0], [1, 0], [0, 1], [1, 1]]
    triangles = create_triangle(points)
    assert len(triangles) == 2


# Test le cas où des triangles sont créés avec 5 points
def test_triangle_created_5_points():
    """Cas d'une triangulation avec cinq points."""
    points = [[0, 0], [1, 0], [0, 1], [1, 1], [2, 2]]
    triangles = create_triangle(points)
    assert len(triangles) == 4


# Test le cas où tous les points sont utilisés
def test_all_point_used():
    """Vérification de l'utilisation de tous les points."""
    points = [[0, 0], [1, 0], [0, 1], [1, 1]]
    triangles = create_triangle(points)

    used_index = set()
    for triangle in triangles:
        used_index.update(triangle)

    assert len(used_index) == len(points)


def test_circumcircle():
    """Vérification du centre et du rayon du cercle circonscrit."""
    center_x, center_y, radius = circumcircle((0, 0), (2, 0), (0, 2))

    assert center_x == pytest.approx(1)
    assert center_y == pytest.approx(1)
    assert radius == pytest.approx(2**0.5)


def test_triangulation_with_interior_point():
    """Cas d'une triangulation avec un point intérieur."""
    points = [[0, 0], [2, 0], [2, 2], [0, 2], [1, 1]]

    triangles = create_triangle(points)
    used_indices = {index for triangle in triangles for index in triangle}

    assert len(triangles) == 4
    assert used_indices == set(range(len(points)))


def test_triangulation_with_collinear_points_on_hull_edge():
    """Cas de points alignés sur une arête de l'enveloppe convexe."""
    points = [[0, 0], [1, 0], [2, 0], [2, 2], [0, 2]]

    triangles = create_triangle(points)
    used_indices = {index for triangle in triangles for index in triangle}

    assert len(triangles) == 3
    assert used_indices == set(range(len(points)))


def test_triangulation_respects_delaunay_property():
    """Vérification de la propriété de Delaunay."""
    points = [[0, 0], [2, 0], [2, 2], [0, 2], [1, 1]]

    for triangle in create_triangle(points):
        center_x, center_y, radius = circumcircle(
            *(points[index] for index in triangle)
        )

        for index, (x, y) in enumerate(points):
            if index not in triangle:
                assert not is_point_inside_circle(x, y, radius, center_x, center_y)


# -- TEST CASSÉ VOLONTAIRE --


# Test le cas où il n'y a pas assez de points
def test_triangle_not_enough_points():
    """Erreur attendue avec moins de trois points."""
    points = [[0, 0], [1, 1]]

    with pytest.raises(ValueError):
        create_triangle(points)


# Test le cas où 3 points sont alignés
def test_triangle_with_3_aligned_points():
    """Erreur attendue lorsque trois points sont alignés."""
    points = [[0, 1], [1, 1], [2, 1]]
    with pytest.raises(ValueError):
        create_triangle(points)


# Test le cas où 4 points sont alignés
def test_triangle_with_4_aligned_points():
    """Erreur attendue lorsque quatre points sont alignés."""
    points = [[0, 0], [1, 1], [2, 2], [3, 3]]
    with pytest.raises(ValueError):
        create_triangle(points)


# Test le cas où des points sont en double
def test_triangle_duplicate_points():
    """Erreur attendue lorsque le pointset contient des doublons."""
    points = [[0, 0], [0, 0], [1, 0], [0, 1]]
    with pytest.raises(ValueError):
        create_triangle(points)


# Test le cas où les coordonnées sont très éloignées
def test_triangle_gap_coordinates():
    """Cas de coordonnées réparties sur une grande étendue."""
    points = [[-1000.5, -2000.5], [1000.5, -2000.5], [0.0, 3000.0]]
    triangles = create_triangle(points)
    assert len(triangles) == 1
