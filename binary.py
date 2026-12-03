import struct

# Encoder un pointset en binaire
def encode_pointset(points):
    if not points:
        raise ValueError("Le pointset est vide")

    data = struct.pack("<I", len(points))
    for point in points:
        data += struct.pack("<ff", *point)
    return data

def decode_pointset(data):
    pass

def encode_triangles(points, triangles):
    pass

def decode_triangles(data):
    pass