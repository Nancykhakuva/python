#if else
score=int(input("Enter you score"))
if score>=80 and score<=100:
    print("Grade A")
elif score>=70 and score<80:
    print("Grade B")
elif score>=60 and score<70:
    print("Grade C")
elif score>=40 and score<60:
    print("Grade D")
elif score>=0 and score<40:
    print("Grade E")
else:
    print("Enter a number betweeen 0 and 100")
    
#while loop
i=0
while i<=5:
    print(i)
    i+=1
    
#for loop
for y in 'python':
    print(y)