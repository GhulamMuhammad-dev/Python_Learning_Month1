from datetime import datetime

now = datetime.now()
print(now, "Ghulam Muhammad", "Master python")

age=30
print("My age is "+ str(age))
print (f"My age is {age}")

length=float(int("23"))
print(length)

print(11/2)
print(11//2)
print(10%2)

print(4**2)



# birth_year=int(input("Enter Your birth year"));

# current_year=datetime.today().year
# print(current_year)
# your_age=current_year-birth_year
# print(f"Your Age is : {your_age}")
# age_in_month=your_age*12
# print(f"Your age in months are : {age_in_month}")

# principal=int(input("Enter the toatl amount you give or take : "))
# rate=int(input("Enter the rate interest in percent: "))
# total_time=float(input("Enter Time in year :"))

# rate=rate/100
# total_interest=(principal*rate)*total_time
# print(total_interest)


# person_height=float(input("Enter your height in meters"))
# person_weight=int(input("Enter your weight in kg"))

# total_bmi=person_weight/(person_height*person_height)

# print(total_bmi)
# if total_bmi<18.5:
#   print("your are under weight ")
# elif total_bmi >18.5 and total_bmi <24.9:
#   print("Your weight is healthy")
# elif total_bmi >25 and total_bmi <29:
#   print("You are over weight")
# else:
#   print("You are Obesity")


# the_number=int(input("Enter the Number"))

# if (the_number%2)>0:
#   print("Its a odd number")
# else:
#   print("Its a even number")


# temp_celsius=int(input("Enter the temperature in celsius"))
# temp_convert=(temp_celsius*1.8)+32;
# temp_fahrenheit=temp_convert
# print(f"The temperature {temp_celsius} in fahrenheit is {temp_fahrenheit}")

product_one=int(input("Enter the price of first product"))
product_two=int(input("Enter the price of second product"))
product_third=int(input("Enter the price of third product"))

total_price=product_one+product_two+product_third

discount_percent=int(input("Enter the discount in percent"))

discount_percent/=100
discount_price=total_price*discount_percent

total_price-=discount_price
print(f"The total discount price is : {discount_price}")
print(f"The total  price is : {total_price}")
