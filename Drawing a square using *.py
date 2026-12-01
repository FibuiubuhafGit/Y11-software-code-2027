length = int(input('Enter the length of the side? '))
#Get user input
print('* ' * length)
#prints the top line
if length >= 2:
    for i in range((length-2)):
        print('*' + '  ' * (length-2) + ' *')
        # if the length is greater than 2 it will print an asterisk
        #followed by x number of spaces followed by a final space and asterisk
if length > 1:
    print('* ' * length) #if the length is greater than 1 print the last line
                         #prevents a double if the input is 1

