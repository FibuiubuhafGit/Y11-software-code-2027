import math #required for the .ceil func

def KG_Per_kWh(electricity):   #Defines the function for later use
    KgPerkWh = electricity/0.89
    return KgPerkWh

def How_many_balloons(kg_value):        #Defines the function for later use
    balloons = math.ceil(kg_value/0.05)
    return balloons

electricity = float(input("Electricity in kWh? ")) #gets user input as a decimal
emissions = KG_Per_kWh(electricity) #uses the KG_Per_kWh func
Total_balloon = How_many_balloons(emissions) #uses the How_many_balloons func
print(f'{Total_balloon} balloons') #prints out the fianl result

x
