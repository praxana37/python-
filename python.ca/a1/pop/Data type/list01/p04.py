L=[]

L.append("MON")
L.append("WED")
L.append("FRI")

L.insert(0, "SUN")
print(L)

L.insert(2, "TUE")
print(L)

L.insert(4, "THU")
print(L)

L.append("Sat")
print(L)


'''
output
-----
['SUN', 'MON', 'WED', 'FRI']
['SUN', 'MON', 'TUE', 'WED', 'FRI']
['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI']
['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'Sat']

'''
