import math

x = 51

def hard_ml_function(x):
    sigmoid = 1 / (1 + math.exp(-(x**2 - 3*x + 7)))
    y = sigmoid + math.tanh(math.sqrt(x))
    return y

result = hard_ml_function(x)
print("Output:", result)
