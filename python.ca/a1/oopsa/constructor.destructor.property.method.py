class plus:
    def __init__(self):
        self.__x=0
        self._y=0
        self.z=0
        print('Default constructor have no parameter')

    def setXYZ(self):
        self.__x=10
        self._y=100
        self.z=1000

    def show(self):
        print("x:", self.__x)
        print("y:", self._y)
        print("z:", self.z)


    def __del__(self):
        del self.__x
        del self._y
        del self.z
        print('Destructor')

print('Welcome')

obj=plus()


obj.show()
obj.setXYZ()
obj.show()


del obj

print('Thanks, visit again')
        
'''
Welcome
Default constructor have no parameter
x: 0
y: 0
z: 0
x: 10
y: 100
z: 1000
Destructor
Thanks, visit again
'''
