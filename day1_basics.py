# Day 1: Python Basics

# Variables
name = "Diego"

# Function
def greet(person):
    return f"Hello, {person}!"

print(greet(name))

# Loops and conditionals
scores = [88, 92, 77]
for score in scores:
    if score > 85:
        print("High score:", score)

# Lambda + map
squared = list(map(lambda x: x**2, scores))
print("Squared scores:", squared)
