a = float(input("Enter side A: "))
b = float(input("Enter side B: "))
c = float(input("Enter side C: "))
unit = str(input("Enter your unit: "))
if a + b > c and b + c > a and a + c > b:
    s = (a + b + c) / 2
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    print(f"Area is:{area} {unit}")
else:
    print("Your triangle makes no sense")
        