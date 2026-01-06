class calcu:

    def __init__(self, x=0, y=0):
        print("Parameterized constructor called")
        self.x=x
        self.y=y
        return

    def __del__(self):
        print("destructor called")
        return


obj1=calcu()
print(obj1.x)
print(obj1.y)

obj2=calcu(3, 2)
print(obj2.x)
print(obj2.y)


# del obj1, obj2

'''
Parameterized constructor called
0
0
Parameterized constructor called
3
2
'''
