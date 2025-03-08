import ast
n = ast.literal_eval(input())

# 将整数转换为字符串，以便可以迭代每一位数字
n_str = str(n)

for i in range(len(n_str) - 1):
    if n_str[i] == n_str[i + 1]:
        print("True")
        break
else:
    print("False")