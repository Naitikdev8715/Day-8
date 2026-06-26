speed1 = 10
speed2 = 20
speed3 = 30
sum = speed1+speed2+speed3
average = sum/3
print("average = ", average)
if average > speed1 and average > speed2 and average > speed3:
    print(average, "is higher than ", speed1, speed2, speed3)
elif average > speed1 and average > speed2:
     print(average, "is higher than ", speed1, speed2)
elif average > speed1 and average > speed3:
    print(average, "is higher than ", speed1, speed3)
elif average > speed2 and average > speed1:
     print(average, "is higher than ", speed1, speed2)
elif average > speed2 and average > speed3:
    print(average, "is higher than ", speed2, speed3)
elif average > speed3 and average > speed2:
     print(average, "is higher than ", speed3, speed2)
elif average > speed3 and average > speed1:
    print(average, "is higher than ", speed1, speed3)
elif average > speed1:
    print(average, "is higher than ", speed1)
elif average > speed2:
    print(average, "is higher than ", speed2)
elif average > speed3:
    print(average, "is higher than ", speed3)
else:
    print("Invalid input")