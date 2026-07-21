print("=" * 50)
print("    FUNDAMENTAL BOOSTER: PERSONAL DATA COLLECTOR")
print("=" * 50)
print("Welcome! This program collects personal details and shows types, ids, and simple calculations.\n")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in centimeters: "))
favorite_number = int(input("Enter your favorite number: "))

CURRENT_YEAR = 2026
birth_year = CURRENT_YEAR - age
height_meters = height / 100
height_as_int = int(height)
favorite_number_squared = favorite_number ** 2
next_age = age + 1

print("\n" + "=" * 50)
print("PERSONAL DATA SUMMARY")
print("=" * 50)
print(f"Name                 : {name}")
print(f"Age                  : {age}")
print(f"Height               : {height} cm")
print(f"Favorite number      : {favorite_number}")
print(f"Estimated birth year : {birth_year}")
print(f"Height in meters     : {height_meters:.2f} m")
print(f"Favorite number ^ 2  : {favorite_number_squared}")
print(f"Age next year        : {next_age}")

print("\n" + "=" * 50)
print("DATA TYPES & MEMORY")
print("=" * 50)
print("Type of name          :", type(name))
print("Type of age           :", type(age))
print("Type of height        :", type(height))
print("Type of favorite number:", type(favorite_number))
print("Type of height_as_int :", type(height_as_int))
print("\n" + "ID of name            :", id(name))
print("ID of age             :", id(age))
print("ID of height          :", id(height))
print("ID of favorite number :", id(favorite_number))
print("ID of height_as_int   :", id(height_as_int))

print("\n" + "=" * 50)
print("THANK YOU")
print("=" * 50)
print(f"Thank you, {name}, for using Fundamental Booster. Goodbye!")
