import ast
import numbers
import math
n = ast.literal_eval(input())
#sum = (1 + n) * n // 2
x = 2 * n 
x = math.sqrt(x)
if x % 1 == 0:
    i = int(x)
    print(i)
else:
    i = int(x)
    print(i + 1)