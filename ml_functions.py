def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def square(x):
    return x * x

def cube(x):
    return x * x * x

def mean(numbers):
    return sum(numbers) / len(numbers)

def maximum(numbers):
    return max(numbers)

def minimum(numbers):
    return min(numbers)

def length(numbers):
    return len(numbers)

def linear_model(x):
    return 2 * x + 1

def accuracy(correct, total):
    return correct / total

def loss(predicted, actual):
    return abs(predicted - actual)

def scale(x):
    return x / 10

def predict(x):
    return linear_model(x)