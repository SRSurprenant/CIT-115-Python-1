import math
#Float Validation
def getFloatInput ( sPrompt , nMinNumberAllowed ) :
    fValue = -1
    while fValue < nMinNumberAllowed :
        try :
            fValue = float ( input ( sPrompt ) )
            if fValue < nMinNumberAllowed :
                print ( "Input must be a positive numeric value" )
                continue
        except ValueError :
            print ( "Input must be a positive numeric value" )
            continue
    return fValue
#Function For Gallons of Paint Needed For The Job
def getGallonsOfPaint ( nSquareFeetOfWall, nFeetPerGallonOfPaint ) :
    return math.ceil ( nSquareFeetOfWall / nFeetPerGallonOfPaint )
#Function For Labor Hours To Paint The Wall
def getLaborHours ( nLaborHoursPerGallon, nTotalGallons ) :
    return nTotalGallons * nLaborHoursPerGallon
#Function For Labor Cost To Paint The Wall
def getLaborCost ( nLaborHoursPerGallon, nPaintingLaborCharge ) :
    return ( nLaborHoursPerGallon * nPaintingLaborCharge )
#Function For Paint Cost To Paint The Wall
def getPaintCost ( nTotalGallons, nPaintPrice ) :
    return nTotalGallons * nPaintPrice
#Function To Determine The State Tax
def getSalesTax ( sPrompt ) :
    fState = input( sPrompt )
    if fState == "CT" :
        fState = .06
    elif fState == "MA" :
        fState = .0625
    elif fState == "ME" :
        fState = .085
    elif fState == "NH" :
        fState = .0
    elif fState == "RI" :
        fState = .07
    elif fState == "VT" :
        fState = .06
    else:
        fState = 0
    return fState
#Function To Show Full Cost Estimate and Make File To Write Data To
def showCostEstimate ( fSquareFoot, fPaintPrice, fFeetPerGallon, fLaborHour, fLaborCharge, fState, sName ) :
    iGallonsOfPaint = getGallonsOfPaint ( fSquareFoot, fFeetPerGallon )
    fHoursOfLabor = getLaborHours ( fLaborHour, iGallonsOfPaint )
    fPaintCost = getPaintCost ( iGallonsOfPaint, fPaintPrice )
    fLaborCost = getLaborCost ( fHoursOfLabor, fLaborCharge )
    fTax = ( fPaintCost + fLaborCost ) * fState
    fTotalCost = fPaintCost + fLaborCost + fTax
    print ( "Gallons of paint: " + str ( iGallonsOfPaint ) )
    print ( "Hours of labor: " + f"{fHoursOfLabor:,.2f}" )
    print ( "Paint Charges: $" + f"{fPaintCost:,.2f}" )
    print ( "Labor Charges: $" + f"{fLaborCost:,.2f}" )
    print ( "Tax: $" + f"{fTax:,.2f}" )
    print ( "Total cost: $" + f"{fTotalCost:,.2f}" )
    outfile = open ( sName + '_PaintJobOutput.txt', 'w' )
    outfile.write ( "Enter wall space in square feet: " + str ( fSquareFoot ) + '\n' )
    outfile.write ( "Enter paint price per gallon: " + str ( fPaintPrice ) + '\n' )
    outfile.write ( "Enter feet per gallon: " + str ( fFeetPerGallon ) + '\n' )
    outfile.write ( "How many labor hours per gallon: " + str ( fLaborHour ) + '\n' )
    outfile.write ( "Labor charge per hour: " + str ( fLaborCharge ) + '\n' )
    outfile.write ( "State job is in: " + str ( fState ) + '\n' )
    outfile.write ( "Customer Last Name: " + str ( sName ) + '\n' )
    outfile.write ( "Gallons of paint: " + str ( iGallonsOfPaint ) + '\n' )
    outfile.write ( "Hours of labor: " + f"{fHoursOfLabor:,.2f}" + '\n' )
    outfile.write ( "Paint Charges: $" + f"{fPaintCost:,.2f}" + '\n' )
    outfile.write ( "Labor Charges: $" + f"{fLaborCost:,.2f}" + '\n' )
    outfile.write ( "Tax: $" + f"{fTax:,.2f}" + '\n' )
    outfile.write ( "Total cost: $" + f"{fTotalCost:,.2f}" )
#Main Function
def main ( ) :
     fSquareFoot = getFloatInput ( "Enter wall space in square feet: ", 0 )
     fPaintPrice = getFloatInput ( "Enter paint price per gallon: ", 0 )
     fFeetPerGallon = getFloatInput ( "Enter feet per gallon: ", 0 )
     fLaborHour = getFloatInput ( "How many labor hours per gallon: ", 0 )
     fLaborCharge = getFloatInput ( "Labor charge per hour: ", 0 )
     fState = getSalesTax ( "State job is in: " )
     sName = input ( "Customer Last Name: " )
     showCostEstimate ( fSquareFoot, fPaintPrice, fFeetPerGallon, fLaborHour, fLaborCharge, fState, sName )
main ( )



