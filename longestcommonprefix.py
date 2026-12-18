def suffix_array(s):
    n = len(s)
    sa = list(range(n))
    rank = [ord(char) for char in s]
    step = 1

    while step < n:
        sa.sort(key=lambda i: (
            rank[i],
            rank[i + step] if i + step < n else -1
        ))

        new_rank = [0] * n

        for i in range(1, n):
            previous = sa[i - 1]
            current = sa[i]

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

        if n == 0 or rank[sa[-1]] == n - 1:
            break

        step *= 2

    return sa


def build_lcp(s, sa):
    n = len(s)

    if n < 2:
        return []

    # rank[start] gives the suffix's position in the suffix array.
    rank = [0] * n
    for order, start in enumerate(sa):
        rank[start] = order

    # lcp[i] compares suffixes sa[i] and sa[i + 1].
    lcp = [0] * (n - 1)
    matched = 0

    for start in range(n):
        order = rank[start]

        if order == n - 1:
            matched = 0
            continue

        next_start = sa[order + 1]

        while (start + matched < n
               and next_start + matched < n
               and s[start + matched] == s[next_start + matched]):
            matched += 1

        lcp[order] = matched

        if matched > 0:
            matched -= 1

    return lcp


text = "banana"
sa = suffix_array(text)
lcp = build_lcp(text, sa)

print(sa)   # [5, 3, 1, 0, 4, 2]
print(lcp)  # [1, 3, 0, 0, 2]