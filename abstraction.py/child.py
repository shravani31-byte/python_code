from parent import parent
class child(parent):
    def show(self):
        super().show1
        print("I am child")

a=child()
a.show()
a.show1()
