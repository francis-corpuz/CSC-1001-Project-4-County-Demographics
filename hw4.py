import sys
from build_data import get_data

print(sys.argv)


if len(sys.argv) != 2:
    raise ValueError("Amount of arguments should be two!")

loaded_data = get_data()

try:
    with open(sys.argv[1], "r", encoding="utf-8") as operation:
        list_operations = []
        for component in operation:
            list_operations.append(component.strip().split(":"))

                
except:
    raise FileNotFoundError("Invalid file name!")

for component in list_operations:
    behavior = component[0]
    if behavior == "display":
        for county in loaded_data:
            print("County:", county.county, "\nState:", county.state, "\n2014 Population:", county.population["2014 Population"], "Per Capita Income:", county.income["Per Capita Income"], "\n")