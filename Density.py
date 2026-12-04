# population density calculator
city = str(input("Enter your city"))
population = int(input("how many popualation your city"))
area = float(input("how many aera your city (in sq/km)"))
Density = population/area

print("\nPopulation Density")
print("City:",city)
print("Population:",population)
print("Area:",area)
print("Population Density of ",city,"has",round(Density)) # round esliye use huwa ki big number jo point ata hai o na aaye 