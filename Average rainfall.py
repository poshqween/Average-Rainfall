#set total rainfall and total months
total_rainfall = 0.0
total_months = 0
#ask user for number of years
years = int(input("Enter the number of years: "))

for year in range(1, years + 1):
    print(f"\nYear {year}")
#ask user for rainfall for each month    
    for month in range(1, 13):
        rainfall = float(input(f"Enter rainfall (in inches) for month {month}: "))
        total_rainfall += rainfall
        total_months += 1
#calculate average rainfall
average_rainfall = total_rainfall / total_months
#display results
print("\nResults:")
print("Total months:", total_months)
print("Total rainfall:", f"{total_rainfall}", "inches")
print("Average rainfall per month:", f"{average_rainfall:.2f}", "inches")
