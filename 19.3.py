n = int(input())
масив = list(map(int, input().split()))

є_купою = True

for i in range(n):
    лівий = 2 * i + 1
    правий = 2 * i + 2

    if лівий < n and масив[i] > масив[лівий]:
        є_купою = False
        break

    if правий < n and масив[i] > масив[правий]:
        є_купою = False
        break

print("YES" if є_купою else "NO")
