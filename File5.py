num = input("Enter a number: ")
n = len(num)        
total = 0          
for digit in num:
    total += int(digit) ** n
if total == int(num):
    print("It is an Armstrong number.")
else:
    print("It is not an Armstrong number.")