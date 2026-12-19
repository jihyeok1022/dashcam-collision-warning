from dataclasses import dataclass

@dataclass
class BBox:

    x1: float
    y1: float
    x2: float
    y2: float

    def __post_init__(self):
        if self.x1 >= self.x2 or self.y1 >= self.y2:
            raise ValueError("Invalid bounding box coordinates: x1 must be less than x2 and y1 must be less than y2: {self.x1}, {self.y1}, {self.x2}, {self.y2}".format(self=self))

    def area(self):
        return (self.x2 - self.x1) * (self.y2 - self.y1)

    def center(self):
        return ((self.x1 + self.x2) / 2, (self.y1 + self.y2) / 2)

    def to_xyxy(self):
        return (self.x1, self.y1, self.x2, self.y2)