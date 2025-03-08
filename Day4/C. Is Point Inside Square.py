import ast
x,y = ast.literal_eval(input())
if x >= -1 and x <= 1 and y >= -1 and y <= 1:
    print("True")
else:
    print("False")