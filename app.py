# Study Time Tracker


print("Welcome to the Study Time Tracker!")


hours_input = input("How many hours did you study today? ")


# Try to convert and validate
try:
   hours = float(hours_input)
   if hours < 0:
       print("Please enter a non-negative number.")
       exit()
except ValueError:
   print("Invalid input. Please enter a number.")
   exit()


# Calculation
weekly_hours = hours * 7


# Output
print(f"\nYou are on track to study {weekly_hours:.1f} hours this week.")
print("Keep going!")
