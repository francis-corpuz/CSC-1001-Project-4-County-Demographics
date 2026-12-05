import sys
from build_data import get_data

print(sys.argv)

if len(sys.argv) != 2:
    raise ValueError("Amount of arguments should be two!")


