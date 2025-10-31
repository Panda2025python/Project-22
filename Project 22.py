data = {'a': 10, 'b': 20, 'c': 10, 'd': 30, 'e': 20, 'f': 10}
value = int(input("Enter the value to check frequency for: "))
frequency = list(data.values()).count(value)
print(f"The value {value} appears {frequency} time(s) in the dictionary.")