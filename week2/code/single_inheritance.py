class Father:
    def show(self):
        print("This is Father class")

class Son(Father):
    def display(self):
        print("This is Son class")

s = Son()
s.show()
s.display()
