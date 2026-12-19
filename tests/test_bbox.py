import pytest
from src.bbox import BBox

def test_area():
    b = BBox(100, 50, 300, 200)
    assert b.area() == 30000


def test_center():
    b = BBox(100, 50, 300, 200)
    assert b.center() == (200, 125)


def test_to_xyxy():
    b = BBox(100, 50, 300, 200)
    assert b.to_xyxy() == (100, 50, 300, 200)


def test_invalid_box_raises():
    with pytest.raises(ValueError):
        BBox(300, 50, 100, 200)