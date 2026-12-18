from collections import deque


class AhoCorasick:
    def __init__(self, patterns):
        self.next = [{}]
        self.fail = [0]
        self.output = [[]]

        for pattern in patterns:
            if not pattern:
                raise ValueError("Patterns must be non-empty")

            state = 0

            for char in pattern:
                if char not in self.next[state]:
                    self.next[state][char] = len(self.next)
                    self.next.append({})
                    self.fail.append(0)
                    self.output.append([])
                state = self.next[state][char]

            self.output[state].append(pattern)

        self._build_failure_links()

    def _build_failure_links(self):
        queue = deque()

        for child in self.next[0].values():
            queue.append(child)

        while queue:
            state = queue.popleft()

            for char, child in self.next[state].items():
                queue.append(child)
                fallback = self.fail[state]

                while fallback and char not in self.next[fallback]:
                    fallback = self.fail[fallback]

                self.fail[child] = self.next[fallback].get(char, 0)
                self.output[child].extend(self.output[self.fail[child]])

    def search(self, text):
        matches = []
        state = 0

        for index, char in enumerate(text):
            while state and char not in self.next[state]:
                state = self.fail[state]

            state = self.next[state].get(char, 0)

            for pattern in self.output[state]:
                start = index - len(pattern) + 1
                matches.append((pattern, start))

        return matches


matcher = AhoCorasick(["he", "she", "his", "hers"])
print(matcher.search("ushers"))
# [('she', 1), ('he', 2), ('hers', 2)]