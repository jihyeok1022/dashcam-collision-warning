import time
import numpy as np
from src.geometry.boxes import iou_matrix, iou_matrix_np

rng = np.random.default_rng(0)

def random_boxes(n):
    xy = rng.uniform(0, 1000, (n, 2))    # 왼쪽 위
    wh = rng.uniform(10, 200, (n, 2))    # 너비, 높이
    return np.hstack([xy, xy + wh])      # x1, y1, x2, y2

a = random_boxes(500)
b = random_boxes(500)

t0 = time.perf_counter()
r1 = np.array(iou_matrix(a, b))
t1 = time.perf_counter()
r2 = iou_matrix_np(a, b)
t2 = time.perf_counter()

print("결과 같음:", np.allclose(r1, r2))
print(f"for:   {(t1 - t0) * 1000:.1f} ms")
print(f"numpy: {(t2 - t1) * 1000:.1f} ms")
print(f"{(t1 - t0) / (t2 - t1):.0f}배 빠름")