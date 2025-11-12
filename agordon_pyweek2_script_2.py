print("Welcome to the Trip Budget Calculator!")

name = input("What is your name? ")
days = int(input("How many days will your trip last? "))
daily_budget = float(input("How much money do you plan to spend per day? "))
flight_cost = float(input("Enter the total cost of your flight: "))
hotel_cost = float(input("Enter the total cost of your hotel: "))

total_spending = days * daily_budget
total_trip_cost = total_spending + flight_cost + hotel_cost
average_per_day = total_trip_cost / days

print("\nTrip Summary for", name)
print("Days:", days)
print("Daily budget:", daily_budget)
print("Total trip cost:", total_trip_cost)
print("Average cost per day:", average_per_day)
print("Have a great trip, " + name + "!")