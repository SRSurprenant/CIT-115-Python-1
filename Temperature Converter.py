#Temperature Converter
print( "Stephen Surprenant's Temp Converter:" )

print()
print()

#Inputs
fltTemperature = float( input( "Enter a temperature: ") )
strTempType = input( "Is the temp F for Fahrenheit or C for Celsius? " )

#Fahrenheit Statement
if strTempType == ( "F" or "f" ):
    if fltTemperature > 212:
        print( "Temp can not be > 212" )
    else:
        fltCelsius = ( 5.0 / 9 ) * ( fltTemperature - 32.0 )
        print( "The Celsius equivalent is: " + format( fltCelsius, ".1f" ) )

#Celsius Statement
elif strTempType == ( "C" or "c" ):
    if fltTemperature > 100:
        print( "Temp can not be > 100" )
    else:
        fltFahrenheit = ( 9.0 / 5.0 ) * ( fltTemperature ) + 32
        print( "The Fahrenheit equivalent is: " + format( fltFahrenheit, ".1f" ) )

#Incorrect Statement
else:
    print( "You must enter a F or C" )




