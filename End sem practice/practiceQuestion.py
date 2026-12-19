# print(-7 // 3)
# print(-3 // 8,4 // -9,-7 // -12,0 // -15,-1 // 100,-100 // 10,99 // -100,-101 // 100,-8 // 0, -999 // -1000)
# s = "PLANET"
# print(s[-4:-1], s[::2])
# total = 0
# i = 1
# while i <= 3:
#     j = 1
#     while j <= 4:
#         if j == i + 1:
#             break
#         if j % 2 == 1:
#             total += i
#         j += 1
#     i += 1
# print(total)

# a, b = 42, 30
# while b:
#     a, b = b, a % b
# print(a, b)

d = {"a": 2, "b": 5}
d["a"] = d.get("a", 0) + 4
d["c"] = d.get("c", 0) + d["b"]
print(d["a"], d["c"], len(d))