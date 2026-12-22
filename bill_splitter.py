running_total = 0
print("Number of friends: ")
num_of_friends = int(input(""))
print("Price of appetizers: ")
appetizers = float(input(""))
print("Price of main course: ")
main_courses = float(input(""))
print("Price of desserts: ")
desserts = float(input(""))
print("Price of drinks: ")
drinks = float(input(""))

running_total += appetizers + main_courses + desserts + drinks
print(f'\tTotal bill so far: RM{running_total:.2f}')

print("Enter tip: (xx%)")
tip_percentage = int(input(""))
tip = running_total * tip_percentage / 100
print(f'\tTip amount: RM{tip:.2f}')

running_total += tip
print(f'\tTotal with tip: RM{running_total:.2f}')

final_bill = running_total / num_of_friends
print(f'\tBill per person: RM{final_bill:.2f}')
