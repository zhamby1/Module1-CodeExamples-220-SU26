#these are comments, and do not run in code
#variables store data
#Python is a weakly typed language - means you do not have to declare a data type before assigning value

#Python does have data types just like any other langauge - they are just not explicit
#data types are just what the type of data a variable is or what data you are working with (numerical, text,etc..)
#python supports the following basic types

#int - integer or whole number
#float - decimal number
#string or str - text/string
#bool - True/False

x = 8 #int
y = 3.34 #float
name = "John" #string
is_student = True #bool

#variables hold data and are like the nouns of the programming world
#however, we will also be utilizing functions.  We will start with pre-built functions that are part of python modules/libraries, and then make our own
#function perfom actions or calculations of some type
#function are denoted by the () (you will know something is a function if it is followed by parenthesis)
#the text you put inside the () are called arguments, it is used to pass data to the function

#one prebuilt function we will use is the print function
#this displays data on screen
print(x)
print(y)
print(name)
print(is_student)

#it can also print text, and we can append text to a variable using the ,
print("Your name is", name)

#another function we will use is the input() function
#input allows a user to give the program some information to process
#the data is stored in a variable, and by default comes in as a string
#syntax is variable_name = input("prompt_text")

username = input("What is your username? ")
print("Your username is", username)

#one of the main cool features about variables is that they can change throughout the program
#you can also use the current value of a variable in its *own* calculation

#if I have x = 8, I can say x = x + 2 which would equal ten.  It takes the current value of x, and add the current value plus 2
x = 8
x = x + 2
print(x)