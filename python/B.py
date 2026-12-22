from A import A
class B(A):
    pass
    def show(self):
        super().show()
        print("I am show in parent class")
b=B()
b.show()