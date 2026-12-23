import numpy as np

def iou_single(a,b):
    ix1 = max(a[0], b[0])
    iy1 = max(a[1], b[1])
    ix2 = min(a[2], b[2])
    iy2 = min(a[3], b[3])

    if ix2 - ix1 <= 0 or iy2 - iy1 <= 0:
        return 0

    interBoxSize = (ix2 - ix1) * (iy2 - iy1)
    aBoxSize = (a[2] - a[0]) * (a[3] - a[1])
    bBoxSize = (b[2] - b[0]) * (b[3] - b[1])

    abUnion = aBoxSize + bBoxSize - interBoxSize

    iou = interBoxSize / abUnion

    return iou

def iou_matrix(boxes_a, boxes_b):
    table = []
    for a in range(len(boxes_a)):
        row = []
        for b in range(len(boxes_b)):
            row.append(iou_single(boxes_a[a], boxes_b[b]))
        table.append(row)

    return table

def iou_matrix_np(a, b):
    # a: (N, 4), b: (M, 4), 열 순서는 x1, y1, x2, y2

    #1. 겹친 부분의 좌표 (전부 N x M 표)
    ix1 = np.maximum(a[:, 0][:, None], b[:, 0])
    iy1 = np.maximum(a[:, 1][:, None], b[:, 1])
    ix2 = np.minimum(a[:, 2][:, None], b[:, 2])
    iy2 = np.minimum(a[:, 3][:, None], b[:, 3])

    # 2. 겹친 너비, 높이 (음수면 0)
    iw = np.maximum(ix2 - ix1, 0)
    ih = np.maximum(iy2 - iy1, 0)
    inter = iw * ih

    # 3. 각 박스 넓이: (N,)과 (M,)
    area_a = (a[:, 2] - a[:, 0]) * (a[:, 3] - a[:, 1])
    area_b = (b[:, 2] - b[:, 0]) * (b[:, 3] - b[:, 1])

    # 4. 합집합 (N×M), 그리고 IoU
    union = area_a[:, None] + area_b - inter
    return inter / union


a = np.array([[0, 0, 10, 10], [20, 20, 30, 30]])
b = np.array([[5, 5, 15, 15]])
print(iou_matrix_np(a, b))