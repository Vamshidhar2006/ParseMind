from collections import deque


def parse_transitions(transition_text):
    """
    Input format:
    q0,0=q0,q1
    q0,1=q0
    q1,0=q2
    q1,1=q1,q2
    """

    transitions = {}

    for line in transition_text.strip().splitlines():

        if not line.strip():
            continue

        left, right = line.split("=")

        state, symbol = [x.strip() for x in left.split(",")]

        next_states = {
            x.strip()
            for x in right.split(",")
            if x.strip()
        }

        transitions[(state, symbol)] = next_states

    return transitions


def simulate_nfa(
    states,
    alphabet,
    start,
    final_states,
    transitions,
    string
):

    current_states = {start}

    path = ["{" + ",".join(sorted(current_states)) + "}"]

    for symbol in string:

        next_states = set()

        for state in current_states:

            next_states.update(
                transitions.get((state, symbol), set())
            )

        current_states = next_states

        path.append(
            "{" + ",".join(sorted(current_states)) + "}"
        )

    accepted = any(
        state in final_states
        for state in current_states
    )

    result = "Accepted" if accepted else "Rejected"

    return accepted, path, result