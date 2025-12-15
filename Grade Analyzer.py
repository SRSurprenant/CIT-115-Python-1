# Grade Analyzer

#Inputs & Converting to Ints
strName = input ( "Name of person that we are calculating the grades for: " )
iTest1 = int ( input ( "Test 1: " ) )
iTest2 = int ( input ( "Test 2: " ) )
iTest3 = int ( input ( "Test 3: " ) )
iTest4 = int ( input ( "Test 4: " ) )
strLowest_Grade = input ( "Do you wish to Drop the Lowest Grade Y or N? " )

#Checking Input and Finding Lowest Test Score
if iTest1 and iTest2 and iTest3 and iTest4 < 0 :
    print ( "Test scores must be greater than 0" )
    exit ( )
elif strLowest_Grade == ( "N" or "n" ) :
    fGrade_Average = ( ( iTest1 + iTest2 + iTest3 + iTest4 ) / 4 )
elif strLowest_Grade == ( "Y" or "y" ) :
    if iTest1 < iTest2 and iTest1 < iTest3 and iTest1 < iTest4 :
        fGrade_Average = ( ( iTest2 + iTest3 + iTest4 ) / 3 )
    elif iTest2 < iTest1 and iTest2 < iTest3 and iTest2 < iTest4 :
        fGrade_Average = ( ( iTest1 + iTest3 + iTest4 ) / 3)
    elif iTest3 < iTest1 and iTest3 < iTest2 and iTest3 < iTest4 :
        fGrade_Average = ( ( iTest1 + iTest2 + iTest4 ) / 3)
    else :
        fGrade_Average = ( ( iTest1 + iTest2 + iTest3) / 3 )
else :
    print ( "Enter Y or N to Drop the Lowest Grade." )
    exit ( )

#If statement to find what letter grade is received
if fGrade_Average >= 97.0 :
    strLetter_Grade = "A+"
elif fGrade_Average >= 94.0 <=96.9 :
    strLetter_Grade = "A"
elif fGrade_Average >= 90.0 <=93.9 :
    strLetter_Grade = "A-"
elif fGrade_Average >= 87.0 <=89.9 :
    strLetter_Grade = "B+"
elif fGrade_Average >= 84.0 <=86.9 :
    strLetter_Grade = "B"
elif fGrade_Average >= 80.0 <=83.9 :
    strLetter_Grade = "B-"
elif fGrade_Average >= 77.0 <=79.9 :
    strLetter_Grade = "C+"
elif fGrade_Average >= 74.0 <=76.9 :
    strLetter_Grade = "C"
elif fGrade_Average >= 70.0 <=73.9 :
    strLetter_Grade = "C-"
elif fGrade_Average >= 67.0 <=69.9 :
    strLetter_Grade = "D+"
elif fGrade_Average >= 64.0 <=66.9 :
    strLetter_Grade = "D"
elif fGrade_Average >= 60.0 <=63.9 :
    strLetter_Grade = "D-"
else :
    strLetter_Grade = "F"

#Output
print ( strName + " test average is: " + format ( fGrade_Average, ".1f" ) )
print ( "Letter Grade for the test is: " + strLetter_Grade )