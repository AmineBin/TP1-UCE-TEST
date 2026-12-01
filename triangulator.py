# Vérifie que le point est bien dans le cercle
def is_point_inside_circle(x, y, radius, cx, cy):
    # Si le point est dans le cercle retourner true sinon false
    if (x - cx) ** 2 + (y - cy) ** 2 < radius ** 2:
        return True
    else:
        return False

# Vérifie si le pointset id est vide
def is_point_set_id_empty(pointset_id):
    # Si l'identifiant du point est vide retourner true sinon false
    if pointset_id is None:
        return True
    else:
        return False

# Vérifie si les points sont alignés
def is_point_aligned(p1, p2, p3):
    # Si l'air des points vaut 0 retourner true sinon false
    if (p2[1] - p1[1]) * (p3[0] - p2[0]) == (p3[1] - p2[1]) * (p2[0] - p1[0]):
        return True
    else:
        return False

