import math
n = int(input("你要输入n个数"))
values = []
for i in range(n):
    value = float(input(f"请输入第{i+1}个数值："))
    values.append(value)
average = sum(values) / len(values)
sum_of_squares = sum((x - average) ** 2 for x in values)
result = math.sqrt(sum_of_squares /(n*(n-1)))
print("结果是：", result)
