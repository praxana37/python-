class plus:
    def __init__(self, x):
        self.x=x

    def __add__(self, other):
        return plus(self.x + other.x)

obja=plus(2)
print("obja:", obja.x)

objb=plus(5)
print("obja:", objb.x)

objc=obja + objb
print("objc:", objc.x)


obja=plus(0.2)
print("obja:", obja.x)

objb=plus(0.5)
print("obja:", objb.x)

objc=obja + objb
print("objc:", objc.x)


obja=plus('2')
print("obja:", obja.x)

objb=plus('5')
print("obja:", objb.x)

objc=obja + objb
print("objc:", objc.x)


obja=plus('mon')
print("obja:", obja.x)

objb=plus('day')
print("obja:", objb.x)

objc=obja + objb
print("objc:", objc.x)


'''
obja: 2
obja: 5
objc: 7
obja: 0.2
obja: 0.5
objc: 0.7
obja: 2
obja: 5
objc: 25
obja: mon
obja: day
objc: monday

'''
