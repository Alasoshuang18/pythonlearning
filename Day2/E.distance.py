import ast
import math
x1,y1,x2,y2 = ast.literal_eval(input())
d = math.sqrt((x1 - x2) ** 2 - (y1 - y2) ** 2)
print('%.1f'% d)