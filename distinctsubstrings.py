import sys


def count_distinct_substrings(text):
    transitions = [{}]
    link = [-1]
    length = [0]
    last = 0

    for char in text:
        current = len(transitions)
        transitions.append({})
        length.append(length[last] + 1)
        link.append(0)

        state = last

        while state != -1 and char not in transitions[state]:
            transitions[state][char] = current
            state = link[state]

        if state == -1:
            link[current] = 0
        else:
            next_state = transitions[state][char]

            if length[state] + 1 == length[next_state]:
                link[current] = next_state
            else:
                clone = len(transitions)
                transitions.append(transitions[next_state].copy())
                length.append(length[state] + 1)
                link.append(link[next_state])

                while (state != -1
                       and transitions[state].get(char) == next_state):
                    transitions[state][char] = clone
                    state = link[state]

                link[next_state] = clone
                link[current] = clone

        last = current

    # Each state contributes the lengths between its suffix link and itself.
    return sum(
        length[state] - length[link[state]]
        for state in range(1, len(transitions))
    )


text = sys.stdin.readline().strip()
print(count_distinct_substrings(text))