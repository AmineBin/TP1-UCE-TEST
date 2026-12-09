"""Tests de performance des conversions binaires et de la triangulation."""

import random
import time

import pytest

from binary import (
    decode_pointset,
    encode_pointset,
)
from triangulator import create_triangle


@pytest.mark.perf
def test_perf_binary_encode_1000_points():
    """Mesure l'encodage seul de mille points."""
    random.seed(10)
    points = [
        (random.uniform(0.0, 1000.0), random.uniform(0.0, 1000.0))
        for _ in range(1000)
    ]

    start_time = time.perf_counter()
    encoded = encode_pointset(points)
    execution_time = time.perf_counter() - start_time

    assert len(encoded) == 4 + 8 * len(points)
    assert execution_time < 0.3


@pytest.mark.perf
def test_perf_binary_encode_5000_points():
    """Mesure l'encodage seul de cinq mille points."""
    random.seed(10)
    points = [
        (random.uniform(0.0, 1000.0), random.uniform(0.0, 1000.0))
        for _ in range(5000)
    ]

    start_time = time.perf_counter()
    encoded = encode_pointset(points)
    execution_time = time.perf_counter() - start_time

    assert len(encoded) == 4 + 8 * len(points)
    assert execution_time < 0.3


@pytest.mark.perf
def test_perf_binary_encode_50000_points():
    """Mesure l'encodage seul de cinquante mille points."""
    random.seed(10)
    points = [
        (random.uniform(0.0, 1000.0), random.uniform(0.0, 1000.0))
        for _ in range(50000)
    ]

    start_time = time.perf_counter()
    encoded = encode_pointset(points)
    execution_time = time.perf_counter() - start_time

    assert len(encoded) == 4 + 8 * len(points)
    assert execution_time < 0.5


@pytest.mark.perf
def test_perf_binary_decode_1000_points():
    """Mesure le décodage seul de mille points."""
    random.seed(10)
    points = [
        (random.uniform(0.0, 1000.0), random.uniform(0.0, 1000.0))
        for _ in range(1000)
    ]
    encoded = encode_pointset(points)

    start_time = time.perf_counter()
    decoded_points = decode_pointset(encoded)
    execution_time = time.perf_counter() - start_time

    assert len(decoded_points) == 1000
    assert execution_time < 0.3


@pytest.mark.perf
def test_perf_binary_decode_5000_points():
    """Mesure le décodage seul de cinq mille points."""
    random.seed(10)
    points = [
        (random.uniform(0.0, 1000.0), random.uniform(0.0, 1000.0))
        for _ in range(5000)
    ]
    encoded = encode_pointset(points)

    start_time = time.perf_counter()
    decoded_points = decode_pointset(encoded)
    execution_time = time.perf_counter() - start_time

    assert len(decoded_points) == 5000
    assert execution_time < 0.3


@pytest.mark.perf
def test_perf_binary_decode_50000_points():
    """Mesure le décodage seul de cinquante mille points."""
    random.seed(10)
    points = [
        (random.uniform(0.0, 1000.0), random.uniform(0.0, 1000.0))
        for _ in range(50000)
    ]
    encoded = encode_pointset(points)

    start_time = time.perf_counter()
    decoded_points = decode_pointset(encoded)
    execution_time = time.perf_counter() - start_time

    assert len(decoded_points) == 50000
    assert execution_time < 0.5


# Mesure l'évolution du temps de triangulation selon le nombre de points
@pytest.mark.perf
def test_perf_triangulation_100_points():
    """Mesure la triangulation de cent points aléatoires."""
    random.seed(10)
    points = [
        [random.uniform(0.0, 1000.0), random.uniform(0.0, 1000.0)]
        for _ in range(100)
    ]

    start_time = time.perf_counter()
    triangles = create_triangle(points)
    execution_time = time.perf_counter() - start_time

    assert len(triangles) > 0
    assert execution_time < 2.0


@pytest.mark.perf
def test_perf_triangulation_500_points():
    """Mesure la triangulation de cinq cents points aléatoires."""
    random.seed(10)
    points = [
        [random.uniform(0.0, 1000.0), random.uniform(0.0, 1000.0)]
        for _ in range(500)
    ]

    start_time = time.perf_counter()
    triangles = create_triangle(points)
    execution_time = time.perf_counter() - start_time

    assert len(triangles) > 0
    assert execution_time < 2.0


@pytest.mark.perf
def test_perf_triangulation_1000_points():
    """Mesure la triangulation de mille points aléatoires."""
    random.seed(10)
    points = [
        [random.uniform(0.0, 1000.0), random.uniform(0.0, 1000.0)]
        for _ in range(1000)
    ]

    start_time = time.perf_counter()
    triangles = create_triangle(points)
    execution_time = time.perf_counter() - start_time

    assert len(triangles) > 0
    assert execution_time < 2.0
