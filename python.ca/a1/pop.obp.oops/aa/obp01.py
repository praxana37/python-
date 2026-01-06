class Add:
    def readFristNumber(self):
        try:
            self.fno=int(input('Enter frist number:'))
        except Exception as e:
            print('Error:', e)
            self.fno=0

    def readSecondNumber(self):
        try:
            self.sno=int(input('Enter Second number:'))
        except Exception as e:
            print('Error:', e)
            self.sno=0

    def show(self):
        print(f"{self.fno} + {self.sno} = {self.fno + self.sno}")

obj=Add()
obj.readFristNumber()
obj.readSecondNumber()
obj.show()

'''
output
------
input-output-1
Enter frist number:45
Enter Second number:52
45 + 52 = 97

input-output-2
Enter frist number:Apple
Error: invalid literal for int() with base 10: 'Apple'
Enter Second number:mongo
Error: invalid literal for int() with base 10: 'mongo'
0 + 0 = 0


input-output-3

Enter frist number:ice cream
Error: invalid literal for int() with base 10: 'ice cream'
Enter Second number:61
0 + 61 = 61

input-output-4

Enter frist number:70
Enter Second number:boost
Error: invalid literal for int() with base 10: 'boost'
70 + 0 = 70
'''
