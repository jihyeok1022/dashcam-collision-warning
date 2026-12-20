from src.geometry.boxes import iou_single, iou_matrix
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