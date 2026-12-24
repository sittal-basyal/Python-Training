
num = int(input("Enter a three-digit number: "))

third = num % 10
second = (num // 10) % 10
first = num // 100

total = first + second + third

print("Sum of digits:", total)


'''
123

third = 123 % 10 means 123/10 , remainder that is 3

second = 123//10 gives 12 %10 gives aauxa 2

first number  = 123 //100 gives 1 

'''