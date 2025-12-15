# Function to Receive String & Return A Float
def getFloatInput ( sPrompt, nMinNumberAllowed ) :
    fValue = -1
    while fValue < nMinNumberAllowed :
        try :
            fValue = float ( input( sPrompt ) )
            if fValue < nMinNumberAllowed :
                continue
        except ValueError :
            print( "Input a number that is greater than 0." )
            print()
            continue
    return fValue

#Function to Receive List & Returns Float
def getMedian ( numbers ) :
    nums = sorted ( numbers )
    count = len ( nums )
    mid = count // 2
    if count % 2 == 1 :
        return float ( nums [ mid ] )
    else:
        return ( nums [ mid - 1 ] + nums [ mid ] ) / 2

#Main Function
def main ( ) :
    #Making List Called sales
    sales = [ ]
    #Starting Loop To Ask For Value & Adding To List If It's Valid
    while True :
        fSalesPrice = getFloatInput ( "Enter property sales value: ", .01 )
        sales.append ( fSalesPrice )

        #Asking For Input To Enter More Values or Start Calculations
        while True:
            sValidate = input("Enter another value Y or N: ")
            if sValidate == "Y" or sValidate == "y" :
                break

            #Sorts List, Numbers Each Float, Starts Calculating, & Output
            elif sValidate == "N" or sValidate == "n" :
                sales.sort ( )
                for index, value in enumerate( sales, start = 1 ) :
                    print ( f"Property {index} $   {value:>10,.2f}" )
                minimum = min ( sales )
                maximum = max ( sales )
                total = sum ( sales )
                average = total / len ( sales )
                median = getMedian ( sales )
                commission = total * 0.03
                print ( f"Minimum:     $    {minimum:,.2f}" )
                print ( f"Maximum:     $    {maximum:,.2f}" )
                print ( f"Total:       $    {total:,.2f}" )
                print ( f"Average:     $    {average:,.2f}" )
                print ( f"Median:      $    {median:,.2f}" )
                print ( f"Commission:  $    {commission:,.2f}" )
                exit ( )

            #Repeats Back To The Same Question Since Input Was Invalid
            else:
                continue

main()






