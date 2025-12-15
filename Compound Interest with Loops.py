#Compound Interest with Loops

#Integer Validation For Input
def inputIntValidation ( sPrompt, nMinNumberAllowed ) :
    iValue = -1
    while iValue < nMinNumberAllowed :
        try :
            iValue = int ( input( sPrompt ) )
            if iValue < nMinNumberAllowed :
                print ( "Input must be a positive numeric value" )
                continue
        except ValueError :
            print( "Input must be a positive numeric value" )
            continue
    return iValue
#Float Validation For Input
def inputFloatValidation ( sPrompt, nMinNumberAllowed, nFunctionType ) :
    fValue = -1
    while fValue < nMinNumberAllowed :
        try :
            fValue = float ( input ( sPrompt ) )
            if fValue < nMinNumberAllowed :
                if nFunctionType == 1 :
                    print ( "Input must be 0 or greater" )
                    continue
                elif nFunctionType == 0 :
                    print ( "Input must be a positive numeric value" )
                    continue
        except ValueError :
            if nFunctionType == 1 :
                print ( "Input must be 0 or greater" )
                continue
            elif nFunctionType == 0 :
                print ( "Input must be a positive numeric value" )
                continue
            else :
                continue
    return fValue
#Main Function
def main ( ) :
    fDeposit = inputFloatValidation ( "What is the Original Deposit (positive value) : ", .01, 0 )
    fInterestRate = inputFloatValidation ( "What is the Interest Rate (positive value) : ", .01, 0 )
    iMonths = inputIntValidation ( "What is the Number of Months (positive value) : ", 0 )
    fGoal = inputFloatValidation ( "What is the Goal Amount (can enter 0 but not negative) : ", 0.0, 1 )
    def MonthlyInterest ( fDeposit,fInterestRate) :
      return fDeposit * fInterestRate
    fMonthlyInterestRate = ( fInterestRate / 100 ) / 12
    fAccountBalance = fDeposit
    for iMonth in range ( 1, iMonths + 1 ) :
        fAccountBalance += MonthlyInterest ( fAccountBalance, fMonthlyInterestRate )
        print ( "Month: ", iMonth, "Account Balance is: $" + format ( fAccountBalance, ",.2f" ) )
    iMonth = 0
    fAccountBalance = fDeposit
    while fAccountBalance <= fGoal :
        fAccountBalance += MonthlyInterest(fAccountBalance, fMonthlyInterestRate )
        iMonth += 1
    if fGoal == 0 :
        exit ( )
    else :
        print ( "It will take: ", iMonth, " months to reach the goal of $" + format (fGoal, ",.2f" ) )
#Calling To Main Function For Output
main ( )