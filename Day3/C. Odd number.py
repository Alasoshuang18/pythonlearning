import ast
x1 = ast.literal_eval(input())
if x1 % 2 != 0:
    print("True")
else:
    print("False")