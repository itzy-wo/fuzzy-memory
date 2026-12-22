from parent import parent
class child(parent):
    def show(self):
        #in order to achieve that we can use super()
        super().show()
        print("I am show in child")
c=child()
#will only execute the method in child cause of mro ->child,parent,object
c.show()
#or using parent class name
parent.show(c)