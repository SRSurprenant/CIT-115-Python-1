#Compound Interest Calculator

#Inputs
sPrincipal = input("Enter the starting principal: ") #PV
sRate = input("Enter the annual interest rate: ") #r
sPeriods = input("How many times per year is the interest compounded? ") #m
sCompound = input("For how many years will the account earn interest? ") #t

#Convert
fPrincipal = float(sPrincipal)
fRate = float(sRate)/100
fPeriods = float(sPeriods)
fCompound = float(sCompound)

#Compute
fValue =(fPrincipal * (1 + (fRate / fPeriods))**(fPeriods * fCompound))

#Output
print("At the end of " + sCompound + " years you will have $ " + format(fValue, ".2f"))