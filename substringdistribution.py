import sys


def suffix_array(text):
    n = len(text)
    suffixes = list(range(n))
    rank = [ord(char) for char in text]
    step = 1

    while step < n:
        suffixes.sort(key=lambda i: (
            rank[i],
            rank[i + step] if i + step < n else -1
        ))

        new_rank = [0] * n

        for i in range(1, n):
            previous = suffixes[i - 1]
            current = suffixes[i]

            previous_pair = (
                rank[previous],
                rank[previous + step] if previous + step < n else -1
            )
            current_pair = (
                rank[current],
                rank[current + step] if current + step < n else -1
            )

            new_rank[current] = new_rank[previous] + (
                previous_pair != current_pair
            )

        rank = new_rank

        if rank[suffixes[-1]] == n - 1:
            break

        step *= 2

    return suffixes


def lcp_array(text, suffixes):
    n = len(text)
    if n < 2:
        return []

    rank = [0] * n
    for order, start in enumerate(suffixes):
        rank[start] = order

    lcp = [0] * (n - 1)
    common = 0

    for start in range(n):
        order = rank[start]

        if order == n - 1:
            common = 0
            continue

        next_start = suffixes[order + 1]

        while (start + common < n
               and next_start + common < n
               and text[start + common] == text[next_start + common]):
            common += 1

        lcp[order] = common
        if common:
            common -= 1

    return lcp


def substring_distribution(text):
    n = len(text)
    if n == 0:
        return []

    suffixes = suffix_array(text)
    lcp = lcp_array(text, suffixes)

    # A suffix adds all lengths longer than its LCP with the previous suffix.
    difference = [0] * (n + 2)

    for i, start in enumerate(suffixes):
        shortest_new_length = lcp[i - 1] + 1 if i > 0 else 1
        longest_length = n - start

        if shortest_new_length <= longest_length:
            difference[shortest_new_length] += 1
            difference[longest_length + 1] -= 1

    counts = []
    running = 0

    for length in range(1, n + 1):
        running += difference[length]
        counts.append(running)

    return counts


text = sys.stdin.readline().strip()
print(*substring_distribution(text), sep="\n")