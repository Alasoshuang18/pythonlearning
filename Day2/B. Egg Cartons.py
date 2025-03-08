import ast
eggs = ast.literal_eval(input())
if (eggs % 12) > 0:
   print((eggs // 12) + 1) 
else:
   print(eggs // 12)