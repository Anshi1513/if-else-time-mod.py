num=12
if num>0:
    print('It is a positive number')
else:
    print('It is a negative number')



username="admin"  
password="admin" 
if username=="admin" :
    print("Logged in successfully!")
else:
    print("Wrong password")   


w=float(input("Weight in kg"))
h=float(input("Height in meter"))
bmi=w/(h*h)
if bmi<18.5:
    print(f" your bmi is {bmi}, you are underweight")
elif bmi>=18.5 and bmi<24.9:
    print(f"your bmi is{bmi}, you are healthy")
elif bmi>=25 and bmi<29.5:
    print(f"your bmi is{bmi}, you are overweight")
elif bmi>=30 and bmi<35:
    print(f"your bmi is{bmi}, you are obese")
else:
    print(f"your bmi is {bmi} , you are obese")   



num1=-28 
if num1>0: 
    if num1%2==0:
         print("number is positive and even")

else:
       print("number is positive and odd")  


if num1%2==0:
    print("negative and odd") 
   
else:
    print("negative and odd") 


import datetime
import calendar
current_time=datetime.datetime.now()
print(current_time)

print(calendar.calendar(2024))


marks=95 
if marks<90  and marks>=85:
    print(f"You got A grade")
elif marks<85 and marks>=70:
    print(f"You got B grade")
elif marks<70 and marks>=55:
    print(f"You got c grade")  
elif marks<55 :
    print(f"You have failed") 
else:
    print("You got A+")     




year=int(input("Year:"))
if(year%400==0) or (year%4==0 and year%100!=0):
    print(f"{year}is a leap year")
else:
    print(f"{year}is not a leap year")    




    

            




