import math
radians = false
if input("Degrees or Radians (D/R): ").upper() == "R":
    radians = True

theta = float(input("theta"))

if radians:
    print(str(math.degrees(theta)) + " degrees")
else:
    print(str(math.radians(theta)) + " radians")
