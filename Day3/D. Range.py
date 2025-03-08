import ast
x1,x2 = ast.literal_eval(input())
if x1 > x2:
    print(x2,end=" ")
    print(x1)
else:
    print(x1,end=" ")
    print(x2)