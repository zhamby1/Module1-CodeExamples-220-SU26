#calculations in python consist of your typical math calulations

#adding
x = 7
y = 8
sum = x + y
print(sum)


#subtracting
a = 10
b = 3
difference = a - b
print(difference)

#multiplying
c = 10
d = 7
product = c * d
print(product)

#division
e = 10
d = 2
difference = 10 / 2
print(difference)

#integer division - will drop anything after the decimal place
g = 31
h = 2
integer_quotient = g // h
print(integer_quotient)

#exponents
m = 2
n = 3
exponent = m ** n
print(exponent)

#modulo - remainder of a division number
k = 100 
l = 7
remainder = k % 7
print(remainder)


#how do we use calculations with inputs?
#conversions - inputs come in as string and strings can only be comined or concatonated
number1 = "5"
number2 = "10"
total = number1 + number2
print(total)

#so we have to parse or convert a string input into a numerical value like a float or int
#python has built in functions to do this
#int() - converts value to int
#float() - converts value to float

#in python we can chain functions together to get a input that is converted to either a float or int
number3 = int(input("Please give me a number to add "))
number4 = int(input("Please give me a second number to add "))
myanswer = number3 + number4
print(myanswer)

#float conversion
money1 = float(input("Please give me the amount of money you want to add "))
money2 = float(input("Please give me the second amount of money you want to add "))
mytotal = money1 + money2
print(mytotal)