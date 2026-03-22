# 1) Ask the user to enter their height in centimeters and store it in `height`.
height = float(input("Enter your height in cm:"))

# 2) Ask the user to enter their weight in kilograms and store it in `weight`.
weight = float(input("Enter your weight in kg:"))

# 3) Calculate BMI using the formula:
#    BMI = weight ÷ (height in meters)²
#    (Convert height from cm to meters by dividing by 100.)
#    Store the result in `BMI`.
BMI = weight / (height/100)**2

# 4) Print the BMI value.
print("Your BMI is" , BMI)

# 5) Use if–elif–else to decide the BMI category:
#    - If BMI is 18.4 or less → print "underweight"
#    - Else if BMI is 24.9 or less → print "healthy"
#    - Else if BMI is 29.9 or less → print "over weight"
#    - Else if BMI is 34.9 or less → print "severely over weight"
#    - Else if BMI is 39.9 or less → print "obese"
#    - Else → print "severely obese"
if BMI <= 18.4:
    print("You are underweight")
elif BMI <= 24.9:
    print("You are healthy")
elif BMI <= 29.9:
    print("You are over weight")
elif BMI <= 34.9:
    print("You are severely over weight")
elif BMI <= 39.9:
    print("You are obese")
else:
    print("You are severely obese.")
    