from cs50 import get_int

while True:
    try:
        num = int(input("Height: "))
        if num >= 1 and num <= 8:
            break
    except ValueError:
        continue
for i in range(num):
    stringy = ""
    for j in range(num-i-1):
        stringy = stringy+" "
    for j in range(i+1):
        stringy = stringy+"#"
    stringy = stringy + "  "
    for j in range(i+1):
        stringy = stringy+"#"
    print(stringy)
