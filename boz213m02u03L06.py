#boz213m02u03L06 Üçgen
import math


class Point:
    def __init__(self, x=0.0, y=0.0):
        # Koordinatları özel (private) ve ondalıklı sayı (float) olarak saklıyoruz
        self.__x = float(x)
        self.__y = float(y)

    def getx(self):
        # Özel __x değerini dışarıya döndürür
        return self.__x

    def gety(self):
        # Özel __y değerini dışarıya döndürür
        return self.__y

    def distance_from_xy(self, x, y):
        # Mevcut nokta ile verilen (x, y) koordinatları arasındaki hipotenüsü hesaplar
        return math.hypot(self.__x - x, self.__y - y)

    def distance_from_point(self, point):
        # Mevcut nokta ile başka bir Point nesnesi arasındaki mesafeyi hesaplar
        return self.distance_from_xy(point.getx(), point.gety())




class Triangle:
    def __init__(self, vertice1, vertice2, vertice3):
        # Üç Point nesnesi özel (private) bir liste içinde saklanır
        self.__vertices = [vertice1, vertice2, vertice3]

    def perimeter(self):
        # Üç kenarın uzunluklarını hesaplayıp toplar
        side1 = self.__vertices[0].distance_from_point(self.__vertices[1])
        side2 = self.__vertices[1].distance_from_point(self.__vertices[2])
        side3 = self.__vertices[2].distance_from_point(self.__vertices[0])
        return side1 + side2 + side3


triangle = Triangle(Point(0, 0), Point(1, 0), Point(0, 1))
print(triangle.perimeter())
