weight = float(input("Enter Your Weight (Kg's) :"))
height =float(input("Enter your Height (Meters) :"))

BMI = (weight)/(height)**2

if BMI <18.5 :
    print("Over Weight")
elif BMI<25:
    print("Normal Weight")
elif BMI<30:
    print("Under Weight")
else :
    print("You have a obesee")