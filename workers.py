name=input("Enter Employee Name:")
daily_wage=float(input("Enter Daily Wage:"))
working_days=int(input("Enter Number of working days:"))

total_wage=daily_wage * working_days
total_wage=total_wage+200

print("\n ---Worker payment details---")
print("Employee Name:",name)
print("Daily wage:",daily_wage)
print("Total Working days:",working_days)
print("bonus Amount:Rs.200")
print("Total payable wage:Rs",total_wage)
