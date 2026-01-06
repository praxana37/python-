try:
    fno=int(input('Enter frist number:'))
except Exception as e:
    print('Error:', e)
    fno=0

try:
    sno=int(input('Enter second number:'))
except Exception as e:
    print('Error:',e)
    sno=0

print(f"{fno} + {sno} = {fno + sno}")

'''
output
-----
input-output-1:
Enter frist number:56
Enter second number:63
56 + 63 = 119

input-output-2:
Enter frist number:fox
Error: invalid literal for int() with base 10: 'fox'
Enter second number:63
0 + 63 = 63

input-output-3:
Enter frist number:box
Error: invalid literal for int() with base 10: 'box'
Enter second number:56
0 + 56 = 56

input-output-4:
Enter frist number:fox
Error: invalid literal for int() with base 10: 'fox'
Enter second number:box
Error: invalid literal for int() with base 10: 'box'
0 + 0 = 0

'''

