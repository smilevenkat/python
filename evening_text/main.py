# # #problem 1
# n=int(input("enter your number"))
# start=1
# while start <= n:
#     print(start ** n)
#     start=start+1

# # #problem 2
# x=int(input("enter your value"))
# y=int(input("enter your high value"))
# start=0
# while start < y:
#     print(start+x)
#     start=start+1

# #problem 3    
# n=int(input("enter your number"))
# start=1
# while start <= n:
#     a = start**2 + 1
#     print(a)
#     start = start + 1

year = int(input("enter the year"))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("This is leep year")
else:
    print("Not leep year")    

# year = int(input("Enter a year: "))

# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(year, "is a Leap Year")
# else:
#     print(year, "is Not a Leap Year")
