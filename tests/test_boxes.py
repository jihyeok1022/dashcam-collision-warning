import numpy as np
from src.geometry.boxes import iou_single, iou_matrix, iou_matrix_np
import pytest


def test_partial_overlap():
    assert iou_single([0,0,2,2], [1,1,3,3]) == pytest.approx(1/7)

def test_same_box():
    assert iou_single([0,0,2,2], [0,0,2,2]) == 1.0

def test_far_apart():
    assert iou_single([0,0,1,1], [5,5,6,6]) == 0

def test_touch_corner():
    assert iou_single([0,0,1,1], [1,1,2,2]) == 0

def test_inside():
    assert iou_single([1,1,2,2], [0,0,4,4]) == 1/16

def test_symmetric():
    assert iou_single([0,0,2,2], [1,1,3,3]) == iou_single([1,1,3,3], [0,0,2,2])

def test_matrix():
    a = [[0,0,2,2],[5,5,6,6]]
    b = [[1,1,3,3],[0,0,2,2],[5,5,6,6]]
    m = iou_matrix(a, b)
    assert len(m) == 2 and all(len(row) == 3 for row in m)
    assert m[0] == pytest.approx([1/7, 1.0, 0])
    assert m[1] == [0, 0, 1.0]



def test_iou_matrix_np_known_values():
    a = np.array([[0, 0, 10, 10], [20, 20, 30, 30]])
    b = np.array([[5, 5, 15, 15]])
    expected = np.array([[25 / 175], [0.0]])

    result = iou_matrix_np(a, b)

    assert result.shape == (2, 1)
    assert np.allclose(result, expected)


def test_iou_matrix_np_matches_loop_version():
    a = np.array([[0, 0, 10, 10], [20, 20, 30, 30], [8, 12, 22, 24]])
    b = np.array([[5, 5, 15, 15], [18, 16, 28, 28]])

    assert np.allclose(iou_matrix_np(a, b), np.array(iou_matrix(a, b)))