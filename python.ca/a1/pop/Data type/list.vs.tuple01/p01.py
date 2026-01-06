L=["SUN", "MON", "TUE"]
t=("Jan", "Feb", "Mar")

print(L)
print(t)

print(L[1])
print(t[1])

L[1]='Sat'
print(L[1])

t[1]='Dec'
print(t[1])


'''
output
-----
['SUN', 'MON', 'TUE']
('Jan', 'Feb', 'Mar')
MON
Feb
Sat

    t[1]='Dec'
TypeError: 'tuple' object does not support item assignment

'''
