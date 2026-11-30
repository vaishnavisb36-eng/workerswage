name=input("Enter Employee Name:")
daily_wage=float(input("Enter Daily Wage:"))
working_days=int(input("Enter Number of working days:"))

total_wage=daily_wage * working_days

print("\n ---Worker payment details---")
print("Employee Name:",name)
print("Daily wage:",daily_wage)
print("Total Working days:",working_days)
print("Total payable wage:Rs",total_wage)
