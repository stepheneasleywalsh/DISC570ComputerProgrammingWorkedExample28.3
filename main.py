try:
    x = int(input("Give me an x integer: "))
    y = int(input("Give me an y integer: "))
except ValueError:
    raise ValueError("Your input is not a valid integer :(")

print("x+y",type(x+y))
print("x-y",type(x-y))
print("x*y",type(x*y))
print("x/y",type(x/y))
