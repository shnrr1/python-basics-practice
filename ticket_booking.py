base_price = 15

print("Enter your age: ")
age = int(input(""))

print("Enter your seat type: (Basic, Gold, Premium)")
seat_type = input("").title()

print("Enter your showtime: (Morning, Afternoon, Evening, Night)")
show_time = input("").title()

print("Are you a member? (True or False)")
is_member = input("").strip().lower()

print("Are you going on weekends? (True or False)")
is_weekend = input("").strip().lower()






if age >= 21 or age > 17 and (show_time != 'Evening' or show_time != "Night" or is_member):
    print('\n\n\nTicket booking condition satisfied')
    print('\n\n\nService charges will be applied')
    service_charges = 0
    if seat_type == 'Gold':
        service_charges = 3
    elif seat_type == 'Premium':
        service_charges = 5
    else:
        service_charges = 1

    print(f'\tService charges: RM{service_charges:.2f} [{seat_type}]')

    extra_charges = 0
    if show_time == 'Evening' or 'Night' or is_weekend:
        extra_charges = 2
        print('Extra charges will be applied')
    else:
       print('No extra charges will be applied')

    print(f'\tExtra charges: RM{extra_charges:.2f} [Showtime & Weekend fee]')

    discount = 0
    if is_member:
        discount = 3
        print('User qualifies for membership discount')
    else:
        print('User does not qualify for membership discount')

    print(f'\tDiscount: RM{discount:.2f}')

    final_price = base_price + extra_charges +service_charges - discount
    print(f'\tFinal price of ticket: RM{final_price:.2f}')
else:
    print('\tTicket booking failed due to restrictions')
