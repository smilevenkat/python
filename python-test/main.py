# Question 1:

# A cinema charges:
# * ₹150 for ages under 18
# * ₹250 for ages 18–60
# * ₹100 for ages above 60

# Write a program that asks for age and prints the ticket price.

# Sample Input:
# 65
# Sample Output:
# 100
# x=int(input("enter your age"))
# if x > 1 and x < 18:
#     print("$150")
# elif x > 18 and x < 60:
#     print("$250")
# else:
#     print("$100")        

# Question 2:
# A stadium sells entry passes with the following rules:
# * If age < 12 → Ticket = ₹50
# * If age between 12–59 → Ticket = ₹120
# * If age ≥ 60 → Ticket = ₹80
# Additionally, if the person’s age is a Even number, give a ₹5 discount.
# Get the input from the user and return the final discounted stadium ticket price.
# Sample Input:
# 59
# Sample Output:
# 120

# age =int(input("enter your age"))
# if age > 1 and age < 12:
#      ticket_price=50
# elif age > 12 and age < 59 :
#     ticket_price=120 
# elif age > 60:
#     ticket_price=80
# if age % 2==0:
#     ticket_price -= 5
# print(ticket_price)                             

# Question 3:
# A shopkeeper has n mangoes.
# He wants to pack them into baskets, with 5 mangoes in each basket.
# Write a program to calculate:
# * How many full baskets can be made
# * How many mangoes will be left
# Sample Input:
# 23
# Sample Output:
# Full Basket is 4
# Left Over mangoes is 3

# Input: number of mangoes
# n = int(input("Enter the number of mangoes: "))
# full_baskets = n // 10   
# leftover_mangoes = n % 10
# print("Full Basket is", full_baskets)
# print("Left Over mangoes is", leftover_mangoes)

# Question 4:

# A child has n candies and eats one candy each day until all are finished.

# Write Python program to print how many candies the child ate and how many are left each day.

# Sample Input:
# 3

# Sample Output:
# Day 1 = 2 left
# Day 2 = 1 left
# # Day 3 = 0 left

# n = int(input("Enter the number of candies: "))

# for day in range(1, n + 1):
#     candies_left = n - day
#     print(f"Day {day} = {candies_left} left")

# Question 5:

# An employee gets a monthly salary.

# * If sales ≥ 100 units → bonus = 10%
# * 50–99 units → bonus = 5%
# * <50 → no bonus

# Write a program that asks for salary and sales and prints total salary including bonus.

# Sample Input:
# Enter your salary 40000
# Enter your sales 120

# Sample Output:
# Bonus = 4000
# Total Salary = 44000

# # Get input from the user
# salary = int(input("Enter your salary: "))
# sales = int(input("Enter your sales: "))

# # # Determine bonus percentage
# if sales >= 100:
#     bonus = 0.10 * salary
# elif sales >= 50:
#     bonus = 0.05 * salary
# else:
#     bonus = 0

# # Calculate total salary
# total_salary = salary + bonus

# # Display output
# print("Bonus =", int(bonus))
# print("Total Salary =", int(total_salary))

# Question 6:
# Earnings of a Salesperson:

# * 5% commission for sales ≤ ₹5000
# * 10% for sales 5001–10000
# * 15% for sales > 10000

# Input weekly sales of the salesperson and calculate commission.

# Test Cases with their output:
# 7000 -> 700
# 12000 -> 1800
# # 11000 -> 1650
# sales=int(input("enter your sales a week : "))

# if sales < 5000:
#     com= 0.05 * sales
# elif sales > 5000 and sales < 10000:
#     com = 0.10 * sales
# else :
#     com = 0.15 * sales

# total_commission = sales + com 

# print ("total commission = ", int(com))
# print ("total salary this week = ", int(total_commission))


# Question 7:

# Multi-Item Shopping Discount

# * Price > 100 → 10% discount
# * Price 50–100 → 5% discount
# * Price <50 → no discount

# Print discounted price per item

# Test cases with their output:
# 200 → 180
# 80 → 76
# 40 → 40
# 150 → 135

# price = int(input("enter your shopping value: "))

# if price > 100 :
#     dis = 0.05 * price
# elif price > 50 and price < 100 :
#     dis = 0.10 * price
# else:
#     dis = 0 * price
# total_discount = price - dis

# print("Total discount your order : ",int(dis))
# print("Total amount you will pay :",int(total_discount))

# Question 8:

# A file manager needs to classify files based on their extension.

# .csv  → print output as "This is an Excel File"
# .jpg  → print output as "This is a JPEG File"
# .doc  → print output as "This is a Word File"
# .pdf → print output as "This is a PDF File"
# .py → print output as "This is a Python File"
# .Any other input, print output as "Unknown File Type"

# Print the result based on the input

# Sample Input:
# .csv
# Sample Output:
# This is an Excel file

# Sample input:
# .py
# Sample Output:
# This is a Python File

# file = input("enter your file: ")
# if file == ".csv":
#     print("This is an Excel File")
# elif file == ".jpg":
#     print("This is a JPEG File")
# elif file == ".doc":
#     print("This is a Word File")  
# elif file == ".pdf":
#     print("This is a PDF File") 
# elif file == ".py":
#     print("This is a Python File")     
# else:
#     print("Unknown File Type")     


# Question 9:
# Taxi charges:
# * First 10 km → ₹15/km
# * Next 20 km → ₹12/km
# * Beyond 30 km → ₹10/km

# Estimate the Taxi charges based on the input and print the output.

# Sample Input:
# 15  → 180
# 35 → 350
# 10 → 150

# taxi = int(input("enter your KM :"))
# if taxi <= 10 :
#     charge = 15 * taxi
# elif taxi > 10 and taxi < 20 :
#     charge = 12 * taxi
# else:
#     charge = 10 * taxi
# print("Total amount for your ride :",charge)       


# Queation--10

# Lily is N years old.
# On every odd birthday (1, 3, 5, …) → she gets 1 toy.
# On every even birthday (2, 4, 6, …) → she gets money.

# The money starts at ₹10 on her 2nd birthday.
# On each next even birthday, it increases by ₹10 more:

# 2nd birthday → ₹10
# 4th birthday → ₹20
# 6th birthday → ₹30
# and so on.

# At the end, print the following:
# * Number of toys Lily has.
# * Total money she has (money from even birthdays after brother takes ₹1).

# Input
# * Lily’s age (N)
# * Nothing else (price of toys is not needed because we are not selling)

# Output
# * Number of toys
# * Total money (formatted with 2 decimal places)

# Sample TestCase:

# Input
# 10
# Output
# 5
# 150.00

# N = int(input('enter '))

# toy=0
# amount=0

# for i in range(1,N+1):

#     if i%2==1:
#         toy = toy+1
#     else:
#         amount = amount+(10*i)//2

# print('Total toys',toy)
# print("Total amount she have" ,amount)


# # 4.problem

# n = int(input("enter the number of candies"))
 
# for i in range(1,n+1):
#     candies_left= n-i
     
#     print(f'day{i} remidercandy {candies_left}')
   

n = int(input("enter the number"))
fact = 1

for i in range(1, n +1):
    fact = fact * i
print(fact)
