
import sys

def calculate_material(bottles, grams):
    total = bottles * grams
    kg = total / 1000
    return kg

if __name__ == "__main__":
    bottles = int(sys.argv[1])
    grams = int(sys.argv[2])

    result = calculate_material(bottles, grams)

    print("Number of Bottles:", bottles)
    print("Material Required:", result, "KG")
