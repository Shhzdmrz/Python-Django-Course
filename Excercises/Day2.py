# saved = 0

# while saved < 100:
#     money = int(input("How much are you adding? "))
#     saved += money
#     print("Total saved:", saved)

# print("Goal reached! You have", saved)


# num = input('Enter your number: ')
# num = int(num)
# num_result = num % 2 == 0
# if(num % 2 == 0):
#     print(f"{num} is even")
# else:
#     print(f"{num} is odd")
# print(f"{num_result == True}")


# bill = float(input("Enter your bill amount: "))
# friends_count = int(input("Total friend: "))
# service_charge = bill * 10 / 100 # 10% total bill charge
# total_bill = float(service_charge + bill) # included service charge to bill
# each_pay = total_bill / friends_count

# print(f"Total service charge: {service_charge}")
# print(f"Total amount: {total_bill}")
# print(f"Each friend amount: {each_pay}")
# print(f"Rounded amount: {each_pay:.0f}")

# stored_email = "usernamesomethingtomatch@gmail.com"
# email = input("Enter your email: ").strip().lower()
# if(len(email) == 16):
#     print("Email is valid.")
# else:
#     print("Email is invalid.")

# email.replace('gmail', 'outlook')
# print(email.__reversed___)
# if(stored_email == email):
#     print("Email matched")
# else: 
#     print("Email does not match.") 

cnic = input("Please enter your CNIC: ")
age = input("Please enter your age: ")
phone = input("Please enter your phone number: ")
if(len(cnic) > 0 and len(age) > 0):
    if(len(phone) > 0):
        print('All fields are filled.')
    else:
        print('Please enter your phone number.')
else:
    print('Please fill all fields.')
