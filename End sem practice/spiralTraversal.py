r, c = map(int, input().split())
matrix = []
for i in range(r):
    matrix.append(list(map(int, input().split())))

top = 0
left = 0
bottom = len(matrix) - 1
right = len(matrix[0]) - 1
ans = []

while top <= bottom and left <= right:
    for i in range(left, right):
        ans.append(matrix[top][i])

    for j in range(top, bottom + 1):
        ans.append(matrix[j][right])

    if top < bottom:
        for i in range(right - 1, left, -1):
            ans.append(matrix[bottom][i])

    if left < right:
        for j in range(bottom, top, -1):
            ans.append(matrix[j][left])

    top += 1
    left += 1
    bottom -= 1
    right -= 1

print(*ans)