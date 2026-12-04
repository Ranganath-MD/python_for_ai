vehicle = {
  "model": "Mustang",
  "make": "Ford",
  "year": 1964,
  "mileage": 50000
}

for key, value in vehicle.items():
  print(f"{key}: {value}")

vehicle2 = vehicle.copy()
vehicle2["number_of_tires"] = 4

vehicle2.pop("mileage")

print(vehicle2)