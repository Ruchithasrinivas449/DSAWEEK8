def rolling_hash_search(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))

    n, m = len(text), len(pattern)
    if m > n:
        return []

    base = 256
    mod1 = 1_000_000_007
    mod2 = 1_000_000_009

    high1 = pow(base, m - 1, mod1)
    high2 = pow(base, m - 1, mod2)

    pattern_hash1 = pattern_hash2 = 0
    window_hash1 = window_hash2 = 0

    for i in range(m):
        pattern_hash1 = (pattern_hash1 * base + ord(pattern[i])) % mod1
        pattern_hash2 = (pattern_hash2 * base + ord(pattern[i])) % mod2
        window_hash1 = (window_hash1 * base + ord(text[i])) % mod1
        window_hash2 = (window_hash2 * base + ord(text[i])) % mod2

    matches = []

    for start in range(n - m + 1):
        if (window_hash1 == pattern_hash1
                and window_hash2 == pattern_hash2
                and text[start:start + m] == pattern):
            matches.append(start)

        if start < n - m:
            old_char = ord(text[start])
            new_char = ord(text[start + m])

            window_hash1 = (window_hash1 - old_char * high1) % mod1
            window_hash1 = (window_hash1 * base + new_char) % mod1

            window_hash2 = (window_hash2 - old_char * high2) % mod2
            window_hash2 = (window_hash2 * base + new_char) % mod2

    return matches


print(rolling_hash_search("abracadabra", "abra"))  # [0, 7]