# General Productivity
# Programmed with Python by Asael Polanco

performance = "Very Well Done"
bonus_amount = 200.00
base_pay = 57
bonus_percentage = 60

if performance == "Very Well Done":
     if base_pay < 200:
          bonus_percentage = 75
     else:
          bonus_percentage = 60
elif performance == "Well Done":
     if base_pay < 100:
         bonus_percentage = 1
     else:
          bonus_percentage = 40

print("Employee Name: James Patterson")
print("Employee Bonus: $75.00") 