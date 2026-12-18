def suffix_array(s):
    n = len(s)
    suffixes = list(range(n))
    rank = [ord(char) for char in s]
    step = 1

    while step < n:
        suffixes.sort(
            key=lambda i: (
                rank[i],
                rank[i + step] if i + step < n else -1
            )
        )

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


print(suffix_array("banana"))  # [5, 3, 1, 0, 4, 2]