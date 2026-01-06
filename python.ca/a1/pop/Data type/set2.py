x={"aa", "bb", "cc", "BB", "cc", "bb"}
y=frozenset({"aa", "bb", "cc", "BB", "cc", "bb"})
print(x)

print(y)

print(x.update({}))


'''
output
------
{'BB', 'cc', 'bb', 'aa'}
frozenset({'BB', 'cc', 'bb', 'aa'})
None
'''
