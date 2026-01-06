class plus:
    def __init__(self, x):
        self.x=x

    def __add__(self, other):
        return plus(self.x + other.x)

obja=plus(2)
print("obja:", obja.x)


objb=plus(2)
print("objb:", obja.x)

objc=obja + objb
print("objc:", objc.x)

obja=plus(0.2)
print("obja:", obja.x)

objb=plus(0.5)
print("objb:", objb.x)


objc=obja + objb
print("objc:", objc.x)


obja=plus('2')
print("obja:", obja.x)


objb=plus('5')
print("objb:", objb.x)


objc=obja + objb
print("objc:", objc.x)


obja=plus('sun')
print("obja:", obja.x)


objb=plus('day')
print("objb:", objb.x)


objc=obja + objb
print("objc:", objc.x)


'''
obja: 2
objb: 2
objc: 4
obja: 0.2
objb: 0.5
objc: 0.7
obja: 2
objb: 5
objc: 25
obja: sun
objb: day
objc: sunday
'''
