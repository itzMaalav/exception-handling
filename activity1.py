try:
    number = int(input('enter as a number: '))
    print("The number entered is", number)
#using value error 
except ValueError as ex:
    print("Exception:", ex)
