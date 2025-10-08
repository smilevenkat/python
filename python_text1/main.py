# problem 3
# def calculate_bill(consumer_type, units):
#     if consumer_type == "residential":
#         if units <= 100:
#             print(units * 3)
#         elif units <= 200:
#             print(100 * 3 + (units - 100) * 5)
#         else:
#             print(100 * 3 + 100 * 5 + (units - 200) * 7)
#     elif consumer_type == "commercial":
#         if units <= 100:
#             print(units * 5)
#         elif units <= 200:
#             print(100 * 5 + (units - 100) * 7)
#         else:
#             print(100 * 5 + 100 * 7 + (units - 200) * 10)
#     else:
#         return "Invalid consumer type"
# ctype = input("Enter consumer type (Residential/Commercial): ").strip().lower()
# units = int(input("Enter units consumed: "))
# print("Total Bill: ₹", calculate_bill(ctype, units))
# problem 4 Input distance
distance = int(input("Enter distance in km: "))
# Calculate fare based on slabs
if distance <= 5:
    fare = distance * 10
elif distance <= 15:
    fare = (5 * 10) + (distance - 5) * 8
else:
    fare = (5 * 10) + (10 * 8) + (distance - 15) * 6
# Apply minimum fare
fare = max(fare, 50)
# Output
print("Total Fare: ₹", fare)
#problem 5
# Input
a = int(input("Enter side 1: "))
b = int(input("Enter side 2: "))
c = int(input("Enter side 3: "))
# Check validity (Triangle Inequality Theorem)
if a + b <= c or a + c <= b or b + c <= a:
    print("Not a valid triangle")
else:
    # Classification
    if a == b == c:
        print("Equilateral")
    elif a == b or b == c or a == c:
        print("Isosceles")
    else:
        print("Scalene")
# problem 6
# Input
n = int(input("Enter a number: "))
# Check divisibility
if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)
# problem 7
# Input
stream = input("Enter stream (Science/Commerce/Arts): ").strip()
match stream:
    case "Science":
        sub = input("Enter choice (Medical/Engineering): ").strip()
        match sub:
            case "Medical":
                print("Chosen Path: Science → Medical")
            case "Engineering":
                print("Chosen Path: Science → Engineering")
            case _:
                print("Invalid sub-choice for Science")
    case "Commerce":
        sub = input("Enter choice (CA/B Com): ").strip()
        match sub:
            case "CA":
                print("Chosen Path: Commerce → CA")
            case "B Com":
                print("Chosen Path: Commerce → B Com")
            case _:
                print("Invalid sub-choice for Commerce")
    case "Arts":
        sub = input("Enter choice (History/Literature): ").strip()
        match sub:
            case "History":
                print("Chosen Path: Arts → History")
            case "Literature":
                print("Chosen Path: Arts → Literature")
            case _:
                print("Invalid sub-choice for Arts")
    case _:
        print("Invalid stream")
# problem 8
# Input
time = int(input("Enter show time (in 24-hour format): "))
# Check slot
if 9 <= time < 12:
    print("Morning Show")
elif 12 <= time < 16:
    print("Matinee Show")
elif 16 <= time < 20:
    print("Evening Show")
else:
    print("Night Show")
# problem 9
# Input
km = float(input("Enter value in kilometers: "))
choice = int(input("Choose conversion:\n1 → Meters\n2 → Centimeters\n3 → Millimeters\n4 → Miles\nEnter choice: "))
# Conversion
match choice:
    case 1:
        print(f"{km} km = {km * 1000} meters")
    case 2:
        print(f"{km} km = {km * 100000} centimeters")
    case 3:
        print(f"{km} km = {km * 1000000} millimeters")
    case 4:
        print(f"{km} km = {km * 0.621371} miles")
    case _:
        print("Invalid choice")
# problem 10
# Input
mode = input("Enter payment mode (UPI/Card/NetBanking/COD): ").strip()
# Check payment mode
match mode:
    case "UPI":
        print("You selected UPI payment")
    case "Card":
        print("You selected Debit/Credit Card payment")
    case "NetBanking":
        print("You selected Net Banking")
    case "COD":
        print("You selected Cash on Delivery")
    case _:
        print("Invalid Payment Mode")