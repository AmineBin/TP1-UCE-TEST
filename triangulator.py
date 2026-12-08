"""Fonctions géométriques et algorithme de triangulation de Delaunay."""

# Vérifie que le point est bien dans le cercle
def is_point_inside_circle(x, y, radius, cx, cy):
    """Indique si un point est strictement à l'intérieur d'un cercle."""
    return (x - cx) ** 2 + (y - cy) ** 2 < radius**2


# Vérifie si le pointset id est vide
def is_point_set_id_empty(pointset_id):
    """Indique si un identifiant de pointset est absent."""
    return pointset_id is None


# Vérifie si les points sont alignés
def is_point_aligned(p1, p2, p3):
    """Indique si trois points sont alignés."""
    return (p2[1] - p1[1]) * (p3[0] - p2[0]) == ((p3[1] - p2[1]) * (p2[0] - p1[0]))


def circumcircle(p1, p2, p3):
    """Cercle circonscrit défini par trois points."""
    ax, ay = p1
    bx, by = p2
    cx, cy = p3

    # Calculer le centre et le rayon du cercle circonscrit
    denominator = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    square_a = ax**2 + ay**2
    square_b = bx**2 + by**2
    square_c = cx**2 + cy**2

    # Calculer les coordonnées du centre et le rayon du cercle circonscrit
    center_x = (
        square_a * (by - cy) + square_b * (cy - ay) + square_c * (ay - by)
    ) / denominator
    center_y = (
        square_a * (cx - bx) + square_b * (ax - cx) + square_c * (bx - ax)
    ) / denominator
    radius = ((ax - center_x) ** 2 + (ay - center_y) ** 2) ** 0.5
    return center_x, center_y, radius


# Crée un triangle à partir d'un ensemble de points
def create_triangle(points):
    """Triangulation de Delaunay des points fournis."""
    nb_points = len(points)
    if nb_points < 3:
        raise ValueError("Il faut au moins 3 points")
    if len({tuple(point) for point in points}) != nb_points:
        raise ValueError("Points en double")
    if all(is_point_aligned(points[0], points[1], other) for other in points[2:]):
        raise ValueError("Tous les points sont alignés")

    # Créer le super-triangle qui englobe tous les points (indices nb_points, +1, +2)
    all_x = [point[0] for point in points]
    all_y = [point[1] for point in points]
    middle_x = (min(all_x) + max(all_x)) / 2
    middle_y = (min(all_y) + max(all_y)) / 2
    margin = max(max(all_x) - min(all_x), max(all_y) - min(all_y)) * 100

    all_points = [tuple(point) for point in points]
    all_points += [
        (middle_x - margin, middle_y - margin),
        (middle_x, middle_y + margin),
        (middle_x + margin, middle_y - margin),
    ]
    triangles = [(nb_points, nb_points + 1, nb_points + 2)]

    # Insérer les points un par un
    for new_index in range(nb_points):
        new_x, new_y = all_points[new_index]

        # Triangles dont le cercle circonscrit contient le nouveau point
        invalid_triangles = []
        for triangle in triangles:
            vertex_a, vertex_b, vertex_c = (all_points[i] for i in triangle)
            center_x, center_y, radius = circumcircle(vertex_a, vertex_b, vertex_c)
            if is_point_inside_circle(new_x, new_y, radius, center_x, center_y):
                invalid_triangles.append(triangle)

        # Contour du trou = arêtes présentes dans un seul triangle invalide
        all_edges = []
        for index_a, index_b, index_c in invalid_triangles:
            all_edges += [(index_a, index_b), (index_b, index_c), (index_c, index_a)]
        hole_border = [
            edge
            for edge in all_edges
            if all_edges.count(edge) + all_edges.count(edge[::-1]) == 1
        ]

        # Retirer les triangles invalides et on relie le point au contour
        triangles = [t for t in triangles if t not in invalid_triangles]
        triangles += [(index_a, index_b, new_index) for index_a, index_b in hole_border]

    # Retirer les triangles qui touchent le super-triangle
    return [triangle for triangle in triangles if max(triangle) < nb_points]
