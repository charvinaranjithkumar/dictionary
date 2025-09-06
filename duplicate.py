student_data={'id1' :{'name':['charvina'],
'class':['C'],
'subject_integeration':['maths,science,english']}}
student_data={'id2' :{'name':['kuralini'],
'class':['a'],
'subject_integeration':['computer,science,english']}}
student_data={'id3' :{'name':['charvina'],
'class':['C'],
'subject_integeration':['maths,science,english']}}
student_data={'id4' :{'name':['disha'],
'class':['B'],
'subject_integeration':['maths,computer,english']}}
result={}
for key,value in student_data.items():
    if value not in result.values():
        result[key]=value
print(result)