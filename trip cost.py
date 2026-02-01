def flight(destination):
    if destination == " dubai":
        return 45000
    
    elif destination == "new york":
        return 50000
    
    elif destination == "berlin":
        return 35000
    
    elif destination == "london":
        return 40000
    
    else:
        return 30000

def hotelcost(days):
    return (days*10000)

def car_cost(days):
    if days>8:
        return days*2500-2000
    
    elif days>5:
        return days*2500-1500
    
    elif days>3:
        return days*2500-1000
    
    else:
        return days*2500
    

def total_cost(destination,days,extra_cost):
    return flight(destination)+hotelcost(days)+car_cost(days)+extra_cost

dest=input("ENTER YOUR DESTINATION: ")
days=int(input("ENTER THE NUMBER OF DAYS YOU WANT TO STAY: "))
extra=int(input('ENTER THE COST OF SHOPPING AND FOOD: '))
print("THE TOTAL TRIP COST IS",total_cost(dest,days,extra))