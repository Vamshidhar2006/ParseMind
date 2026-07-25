# algorithms/dfa.py

def parse_transitions(text):
    """
    Converts transition text into a dictionary.

    Example input:

    q0,0=q1
    q0,1=q0
    q1,0=q2
    q1,1=q1
    """

    transitions = {}

    lines = text.strip().split("\n")

    for line in lines:

        if "=" not in line:
            continue

        left, right = line.split("=")

        state, symbol = left.split(",")

        transitions[(state.strip(), symbol.strip())] = right.strip()

    return transitions


def simulate_dfa(states,
                 alphabet,
                 start_state,
                 final_states,
                 transitions,
                 input_string):
    """
    Simulates the DFA and returns:
    - Accepted or Rejected
    - Transition path
    """

    current_state = start_state

    path = [current_state]

    for symbol in input_string:

        # Invalid symbol
        if symbol not in alphabet:
            return False, path, f"'{symbol}' is not in the alphabet."

        # Missing transition
        if (current_state, symbol) not in transitions:
            return False, path, f"No transition defined for ({current_state}, {symbol})."

        current_state = transitions[(current_state, symbol)]

        path.append(current_state)

    accepted = current_state in final_states

    if accepted:
        message = "String Accepted ✅"
    else:
        message = "String Rejected ❌"

    return accepted, path, message