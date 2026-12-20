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



# iou_single 확인
assert abs(iou_single([0,0,2,2], [1,1,3,3]) - 1/7) < 1e-9   # 일부만 겹침
assert iou_single([0,0,2,2], [0,0,2,2]) == 1.0              # 완전히 같은 박스
assert iou_single([0,0,1,1], [5,5,6,6]) == 0                # 멀리 떨어짐
assert iou_single([0,0,1,1], [1,1,2,2]) == 0                # 모서리만 닿음
assert iou_single([1,1,2,2], [0,0,4,4]) == 0.0625             # 큰 박스 안에 쏙
assert iou_single([0,0,2,2], [1,1,3,3]) == iou_single([1,1,3,3], [0,0,2,2])  # 순서 바꿔도 같음

# iou_matrix 확인
a = [[0,0,2,2],[5,5,6,6]]
b = [[1,1,3,3],[0,0,2,2],[5,5,6,6]]
m = iou_matrix(a, b)
assert len(m) == 2 and all(len(row) == 3 for row in m)      # 2×3 모양
assert abs(m[0][0] - 1/7) < 1e-9
assert m[0][1] == 1.0 and m[0][2] == 0
assert m[1] == [0, 0, 1.0]

print("전부 통과 🎉")