class SuffixAutomaton:
    def __init__(self):
        self.next = [{}]
        self.link = [-1]
        self.length = [0]
        self.last = 0

    def extend(self, char):
        current = len(self.next)
        self.next.append({})
        self.length.append(self.length[self.last] + 1)
        self.link.append(0)

        p = self.last

        while p != -1 and char not in self.next[p]:
            self.next[p][char] = current
            p = self.link[p]

        if p == -1:
            self.link[current] = 0
        else:
            q = self.next[p][char]

            if self.length[p] + 1 == self.length[q]:
                self.link[current] = q
            else:
                clone = len(self.next)
                self.next.append(self.next[q].copy())
                self.length.append(self.length[p] + 1)
                self.link.append(self.link[q])

                while p != -1 and self.next[p].get(char) == q:
                    self.next[p][char] = clone
                    p = self.link[p]

                self.link[q] = clone
                self.link[current] = clone

        self.last = current

    def build(self, text):
        for char in text:
            self.extend(char)

    def contains(self, substring):
        state = 0

        for char in substring:
            if char not in self.next[state]:
                return False
            state = self.next[state][char]

        return True

    def count_distinct_substrings(self):
        # Each state contributes length[state] - length[link[state]].
        return sum(
            self.length[state] - self.length[self.link[state]]
            for state in range(1, len(self.next))
        )


automaton = SuffixAutomaton()
automaton.build("ababa")
print(automaton.contains("bab"))              # True
print(automaton.count_distinct_substrings())  # 9