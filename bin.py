name="Bindiya"
age=35
print(name)
print("My name is Bindiya","My age is 35")
print("My name is:",name,"My age is:",age,"My proffession is:","site relialbity engineer.")
print("My husband is Engagement manager and he is working in Capgemini company.")
item1="Burger"
item2="French fries"
item3="Coke"
Burger=35
Frenchfries=80.6
Coke=50
item4=None
item5=True
item6=False
print(type(item1))
print(type(item2))
print(type(Burger))
print(type(Frenchfries))
print(type(item4))
print(type(item5))
print(type(item6))
a,b=2.5,7
c=a//b
print(c,a/b)
a,b=15,-6
c=a%b
print(c)
Name=input("Name:")
Age=int(input("Age:"))
Designation=input("Designation:")
Salary=(input("Salary:"))
print("Name is:",Name,"Age is:",Age,"Designation is:",Designation,"My salary is:",Salary)
#Taking input from the user and printing statements as per users request
Television=input("Television color:")
if(Television=="Black & white"):
    print("Belongs to 1950s")
elif(Television=="colored"):
    print("Belongs to 1980")
elif(Television=="LED"):
    print("Belongs to 2000")
else:
    print("no value")
#using ternary operator
Salary=input("Salary:")
Job="yes"if Salary=="25 Lakh per annum"else"no"
print(Job)
#using ternary operator with two string values-<stt1>if <condition>else<stt2>
Income=int(input("Income:"))
print("purchase iphone") if Income>=400000 and Income<=50000 else print("no purchase for iphone")
#Clever if/Ternary operator-<var>=(false_val, true_val) [<condition>]
sal=float(input("salary:"))
Tax=sal*(0.2,0.1)[sal<=60000]
print(Tax)
