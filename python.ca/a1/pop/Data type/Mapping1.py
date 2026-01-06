subjects={}

print(subjects)

print(type(subjects))
examresult={"rno": 1001, "sname": "xx", "Mark1":56.5, "Mark2":45}

print(examresult)

examresult["Total"]=examresult["Mark1"] + examresult["Mark2"]
examresult["Avg"]=examresult["Total"] /2
examresult["Result"]="Pass" if examresult["Mark1"] > 34.4 and examresult["Mark2"] else "Fail"

print(examresult)

'''
output
-----
{}
<class 'dict'>
{'rno': 1001, 'sname': 'xx', 'Mark1': 56.5, 'Mark2': 45}
{'rno': 1001, 'sname': 'xx', 'Mark1': 56.5, 'Mark2': 45, 'Total': 101.5, 'Avg': 50.75, 'Result': 'Pass'}
'''
