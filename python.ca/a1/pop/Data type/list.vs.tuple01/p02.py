"""
title:
how to chage value of tuple data type variable
"""


t=("Jan", "Feb", "Mar")
print(t, type(t))

t=list(t)
print(t, type(t))

t[1]="Dec"
print(t, type(t))

t=tuple(t)
print(t, type(t))

'''
('Jan', 'Feb', 'Mar') <class 'tuple'>
['Jan', 'Feb', 'Mar'] <class 'list'>
['Jan', 'Dec', 'Mar'] <class 'list'>
('Jan', 'Dec', 'Mar') <class 'tuple'>

'''
