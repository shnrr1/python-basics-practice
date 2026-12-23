print("Enter distance(miles): ")
distance_mi = int(input(""))

print("Is there rain? (Yes/No)")
is_raining = input("").strip().lower()
rain_true = is_raining == "yes"

print("Do you have a bike? (Yes/No)")
has_bike = input("").strip().lower()
bike_true = has_bike == "yes"

print("Do you have a car? (Yes/No)")
has_car = input("").strip().lower()
car_true = has_car == "yes"

print("Do you have a ride share app? (Yes/No)")
has_app = input("").strip().lower()
app_true = has_app == "yes"

if not distance_mi:
    print("Travel: False")
elif distance_mi <= 1:
    if rain_true == False:
        print("Travel: True")
    else:
        print("Travel: False")
elif distance_mi > 1 and distance_mi <= 6:
    if bike_true == True and rain_true == False:
        print("Travel: True")
    else:
        print("Travel: False")
elif distance_mi > 6:
    if car_true == True or app_true == True:
        print("Travel: True")
    else:
        print("Travel: False")
