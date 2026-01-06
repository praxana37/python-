er={}
print(er, type(er))

er['rno']=1001
er['sname']="x5"
er['M1']=56.5
er['M2']=62

print(er)
print(er.keys())
print(er.values())

er['Total']=er['M1'] + er['M2']
er['Avg']=er['Total'] /2
er['Result']='Pass' if er['M1'] > 34.4 and er['M2'] > 34.4 else 'Fail'


print(er)
print(er.keys())
print(er.values())

er['M2']=20
print(er)

er['Total']=er['M1'] + er['M2']
er['Avg']=er['Total'] /2
er['Result']='Pass' if er['M1'] > 34.4 and er['M2'] > 34.4 else 'Fail'

print(er)

'''
output
------
{} <class 'dict'>
{'rno': 1001, 'sname': 'x5', 'M1': 56.5, 'M2': 62}
dict_keys(['rno', 'sname', 'M1', 'M2'])
dict_values([1001, 'x5', 56.5, 62])
{'rno': 1001, 'sname': 'x5', 'M1': 56.5, 'M2': 62, 'Total': 118.5, 'Avg': 59.25, 'Result': 'Pass'}
dict_keys(['rno', 'sname', 'M1', 'M2', 'Total', 'Avg', 'Result'])
dict_values([1001, 'x5', 56.5, 62, 118.5, 59.25, 'Pass'])
{'rno': 1001, 'sname': 'x5', 'M1': 56.5, 'M2': 20, 'Total': 118.5, 'Avg': 59.25, 'Result': 'Pass'}
{'rno': 1001, 'sname': 'x5', 'M1': 56.5, 'M2': 20, 'Total': 76.5, 'Avg': 38.25, 'Result': 'Fail'}
'''
