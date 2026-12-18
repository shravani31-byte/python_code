from A import A
class B (A):
    def Show(self):
        super().Show()
        print("abcd")

b=B()
b.Show()


