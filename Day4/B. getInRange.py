import ast
x,bounda1,bounda2 = ast.literal_eval(input())
maxx = max(bounda1,bounda2)
minn = min(bounda1,bounda2)
if x > minn and x < maxx:
    print(x)
elif x < minn:
    print(minn)
else:
    print(maxx)