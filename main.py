import geometry

def pointyShapeVolume(x, y, squareBase):
    if squareBase:
        return geometry.squareArea(x) * y / 3
    else:
        return geometry.circleArea(x) * y / 3

print(pointyShapeVolume(5, 10, True))
print(pointyShapeVolume(5, 10, False))