def is_square(a,b):
    if a==b:
        return True
    return False
class rectangle:
    def __init__(self):
        while True: #sjhajhsjahsjadhjh
            try:
                self.a=int(input("введите длинну прямоугольника "))
                if self.a<0:
                    print(f"{self.a} - неположительное число!!!" )
                    continue
                self.b=int(input("введите ширину прямоугольника "))
                if self.b<0:
                    print(f"{self.b} - неположительное число!!!" )
                    continue
                break
            except ValueError:
                print("введите число!")
            return True
    def calc_area(self):
        width=self.a
        height=self.b
        if is_square(self.a, self.b)!=True:
            area=width*height
            res=f"площадь прямоугольника равна = {area}"
        if is_square(self.a, self.b)==True:
            area=width**2 or height**2
            res=f"площадь квадрата равна = {area}"
        return res
    def calc_per(self):
        per=2*self.a + 2*self.b 
        return f"периметр прямоугольника равен = {per}"
    
    @staticmethod
    def choice():
        while True:
            try:
                vopros=int(input("1-площадь прямоугольника\n2-периметр прямоугольника\nвыберите метод\n"))
                if vopros in [1,2]:
                    return vopros
                else:
                    print("1 или 2!!!\n")
            except ValueError:
                print("это не число!!!!\n")
vibor=rectangle.choice()
rect=rectangle()
if vibor==1:
    print(rect.calc_area())
elif vibor==2:
    print(rect.calc_per())