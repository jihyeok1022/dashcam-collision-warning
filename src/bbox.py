class BBox:
    def __init__(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

        if self.x1 >= self.x2 or self.y1 >= self.y2:
            raise ValueError("Invalid bounding box coordinates: x1 must be less than x2 and y1 must be less than y2: {self.x1}, {self.y1}, {self.x2}, {self.y2}".format(self=self))

    def area(self):
        return (self.x2 - self.x1) * (self.y2 - self.y1)

    def center(self):
        return ((self.x1 + self.x2) / 2, (self.y1 + self.y2) / 2)

    def to_xyxy(self):
        return (self.x1, self.y1, self.x2, self.y2)

if __name__ == "__main__":
    b = BBox(100, 50, 3, 200)
    print(b.area(), b.center(), b.to_xyxy())