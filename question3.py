class Father:
    def property(self):
        print(f"Property")
    def Business(self):
        print(f"Business")

class Son(Father):
    def study(self):
        print(f"studying")

class Daughter(Father):
    def dance(self):
        print(f"dancing")

class GrandChild(Son, Daughter):
    def gaming(self):
        print(f"gaming")    

GC = GrandChild()
GC.gaming()
GC.study()
GC.dance()