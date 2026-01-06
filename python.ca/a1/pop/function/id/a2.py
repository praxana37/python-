
print([5,]), "address:", id([5,])
print([5,]), "address:", id([5,])


x=[9,]
y=[9,]

print(x, "address:", id(x))
print(y, "address:", id(y))

'''
output
-----
[5]
[5]
[9] address: 2312811339968
[9] address: 2312833898432
'''
