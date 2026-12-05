import sys
from build_data import get_data

print(sys.argv)
get_data()

if len(sys.argv) != 2:
    raise ValueError("Amount of arguments should be two!")
try:
    with open(sys.argv[1], "r", encoding="utf-8") as operation:
        for line in operation:
            print("Hello")
except:
    raise FileNotFoundError("Invalid file name!")

