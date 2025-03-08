import ast
import math
x1,y1,r1,x2,y2,r2 = ast.literal_eval(input())
ans = math.sqrt((x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2))
ans1 = r1 + r2

if r1 > r2:
    ans2 = r1 - r2
else:
    ans2 = r2 - r1
    
    
if ans >= ans2 and ans <= ans1:
    print("True")
else:
    print("False") 
