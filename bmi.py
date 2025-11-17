def calc_bmi():
    weight=float(input("enter your weight in kgs: "))
    height=float(input("enter your height in m"))
    
    bmi=weight/(height**2)
    print("your BMI is:",bmi)
    
    if bmi<18.5:
        print("you are underweight")
    elif bmi>18.5 and bmi<=25:
        print("you weight is normal,on the right track,keep it.")
    elif bmi>25 and bmi<=30:
        print("Warning!you are overweight")
    else:
        print("DANGER!you are obese")
        
calc_bmi()
    
i=0
for i<=5:
print(i)
    for j=5:
    print(j) 
    j-=1
i+=1