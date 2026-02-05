def hotal_cost(nights):
    return 140*nights
def piane_ride_cost(city):
    if"charlotte"==city:
        return 183
    elif"tampa"==city:
        return 220
    elif"pittsburgh"==city:
        return 222
    elif"los angeles"==city:
        return 475
def rental_car_cost(days):
    if days>=7:
        return 40*days-50
    elif days>=3:
        return 40*days-20
    else:
        return 40*days
def trip_cost(city,days,spending_money):
    return rental_car_cost(days)+ hotel_cost(days)+plane_ride_cost(city)+sepending_money
print("cost of car retal:",rental_car_cost(5))
print("cost of plane ride:",plane_ride_cost("los angeles"))
print("cost of hotel room:",hotal_cast(7))
print("total cast of the trip:",("los angeles"7,500))
print(trip_cost("tampa",6,500))