s1=int(input("Enter your marks in s1: "))
s2=int(input("Enter your marks in s2: "))
s3=int(input("Enter your marks in s3: "))
s4=int(input("Enter your marks in s4: "))
s5=int(input("Enter your marks in s5: "))

total=s1+s2+s3+s4+s5
avg= total/5
print("You got the percent of:",avg,"%")

if avg <= 40:
    print("Fail")
elif avg <= 65:
    print("Second class")
elif avg <= 75:
    print("First class")
else:
    print("Distinction")



