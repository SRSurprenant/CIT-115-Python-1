#Inter Planetary Weights Calculator

#Named Constants
nMERCURY_GRAVITY = 0.38
nVENUS_GRAVITY = 0.91
nMOON_GRAVITY = 0.165
nMARS_GRAVITY = 0.38
nJUPITER_GRAVITY = 2.34
nSATURN_GRAVITY = 0.93
nURANUS_GRAVITY = 0.92
nNEPTUNE_GRAVITY = 1.12
nPLUTO_GRAVITY = 0.066

#Input
sName = input("What is your name: ")
sWeight = input("What is your weight: ")

#Convert
fWeight = float(sWeight)

#Compute
fMercury = fWeight * nMERCURY_GRAVITY
fVenus = fWeight * nVENUS_GRAVITY
fMoon = fWeight * nMOON_GRAVITY
fMars = fWeight * nMARS_GRAVITY
fJupiter = fWeight * nJUPITER_GRAVITY
fSaturn = fWeight * nSATURN_GRAVITY
fUranus = fWeight * nURANUS_GRAVITY
fNeptune = fWeight * nNEPTUNE_GRAVITY
fPluto = fWeight * nPLUTO_GRAVITY

#OutPut
print('{:30}' .format(sName + " here are your weights on our Solar Systems's planets:"))
print('{:30}' .format("Weight on Mercury:") + format(fMercury, "10.2f"))
print('{:30}' .format("Weight on Venus:") + format(fVenus, "10.2f"))
print('{:30}' .format("Weight on our Moon:") + format(fMoon, "10.2f"))
print('{:30}' .format("Weight on Mars:") + format(fMars, "10.2f"))
print('{:30}' .format("Weight on Jupiter:") + format(fJupiter, "10.2f"))
print('{:30}' .format("Weight on Saturn:") + format(fSaturn, "10.2f"))
print('{:30}' .format("Weight on Uranus:") + format(fUranus, "10.2f"))
print('{:30}' .format("Weight on Neptune:") + format(fNeptune, "10.2f"))
print('{:30}' .format("Weight on Pluto:") + format(fPluto, "10.2f"))