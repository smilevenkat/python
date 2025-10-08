purchase = int(input("Enter total purchase amount: "))
member_input = input("Are you a member? (yes/no): ").lower()
member = True 
if 
    member_input == "yes"
 else 
    False
if member:
    points = int(purchase // 10)
else:
    points = 0
print("Reward Points Earned:", points)
