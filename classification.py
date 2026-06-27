# Simple Classification Model Without Imports

# Small dataset
data = [
    [22, "Pass"],
    [35, "Pass"],
    [18, "Fail"],
    [16, "Fail"],
    [28, "Pass"],
    [14, "Fail"]
]

print("Dataset:")
for i in data:
    print(i)

print("\nClassification Results:")

# Simple classification rule
for i in data:
    age = i[0]

    if age >= 20:
        prediction = "Pass"
    else:
        prediction = "Fail"

    print("Age:", age, "Predicted:", prediction, "Actual:", i[1])