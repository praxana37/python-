class AddBase:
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

class AddDerived(AddBase):
    

    def show(self):
        print(f"{self.fno} + {self.sno} = {self.fno + self.sno}")

obj=AddDerived()
obj.readFristNumber()
obj.readSecondNumber()
obj.show()


'''
ouput

input-output-1

Enter frist number:9
Enter Second number:7
9 + 7 = 16

input-output-2
Enter frist number:0.25
Error: invalid literal for int() with base 10: '0.25'
Enter Second number:34
0 + 34 = 34

input-output-3

Enter frist number:43
Enter Second number:coffee
Error: invalid literal for int() with base 10: 'coffee'
43 + 0 = 43

input-output-4
Enter frist number:0.5
Error: invalid literal for int() with base 10: '0.5'
Enter Second number:0.3
Error: invalid literal for int() with base 10: '0.3'
0 + 0 = 0
'''
