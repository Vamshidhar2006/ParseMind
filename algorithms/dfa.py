# algorithms/dfa.py

"""
ParseMind DFA Module

Features
--------
✔ Parse DFA transitions
✔ Validate transitions
✔ Simulate any binary/string DFA
✔ Return transition path
✔ Friendly error messages
"""


def parse_transitions(text):
    """
    Converts transition text into a dictionary.

    Example

    q0,0=q1
    q0,1=q0
    q1,0=q2
    q1,1=q1
    """

    transitions = {}

    lines = text.strip().split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if "=" not in line:
            continue

        left, right = line.split("=")

        if "," not in left:
            continue

        state, symbol = left.split(",")

        state = state.strip()
        symbol = symbol.strip()
        next_state = right.strip()

        transitions[(state, symbol)] = next_state

    return transitions


def validate_dfa(
        states,
        alphabet,
        start_state,
        final_states,
        transitions):
    """
    Checks whether the DFA definition is valid.

    Returns

    True,None

    or

    False,error_message
    """

    # -------------------------
    # Start State
    # -------------------------

    if start_state not in states:
        return False, "Invalid Start State."

    # -------------------------
    # Final States
    # -------------------------

    for state in final_states:

        if state not in states:
            return False, f"Final State '{state}' does not exist."

    # -------------------------
    # Transition Validation
    # -------------------------

    for state in states:

        for symbol in alphabet:

            if (state, symbol) not in transitions:

                return (
                    False,
                    f"Missing transition for ({state}, {symbol})"
                )

            destination = transitions[(state, symbol)]

            if destination not in states:

                return (
                    False,
                    f"Transition points to invalid state '{destination}'"
                )

    return True, None


def simulate_dfa(
        states,
        alphabet,
        start_state,
        final_states,
        transitions,
        input_string):
    """
    Simulates the DFA.

    Returns

    accepted
    path
    message
    """

    # -------------------------
    # Validate DFA
    # -------------------------

    valid, error = validate_dfa(
        states,
        alphabet,
        start_state,
        final_states,
        transitions
    )

    if not valid:

        return (
            False,
            [],
            error
        )

    # -------------------------
    # Start Simulation
    # -------------------------

    current_state = start_state

    path = [current_state]

    for symbol in input_string:

        # Invalid Symbol

        if symbol not in alphabet:

            return (
                False,
                path,
                f"'{symbol}' is not in the alphabet."
            )

        # Missing Transition

        if (current_state, symbol) not in transitions:

            return (
                False,
                path,
                f"No transition defined for ({current_state}, {symbol})"
            )

        current_state = transitions[(current_state, symbol)]

        path.append(current_state)

    # -------------------------
    # Acceptance
    # -------------------------

    accepted = current_state in final_states

    if accepted:

        message = (
            "✅ String Accepted"
        )

    else:

        message = (
            "❌ String Rejected"
        )

    return (
        accepted,
        path,
        message
    )