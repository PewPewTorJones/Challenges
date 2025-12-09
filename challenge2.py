N, M = map(int, input().split())
scores = list(map(int, input().split()))

total_points = sum(scores)
ties = (42 * M - total_points) // 22

print(ties)
