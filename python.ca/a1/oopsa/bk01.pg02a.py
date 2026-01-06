class Base:
    def div(self, x, y):
        return x / y
class Derived(Base):
    def div(self, x, y):
        return f"%.02f" %(x / y)

obj=Base()
print(obj.div(10,3))

obj=Derived()
print(obj.div(10,3))


'''
3.3333333333333335
3.33
'''
