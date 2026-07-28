from graphviz import Digraph
import os


class GraphRenderer:

    def render_dfa(
        self,
        states,
        start_state,
        final_states,
        transitions,
        output_path="static/images/dfa"
    ):
        """
        Generates DFA/NFA graph.

        Supports:
        ✔ DFA
        ✔ NFA
        ✔ Multiple transitions
        ✔ Professional styling
        """

        dot = Digraph(
            "Automata",
            format="png"
        )

        # ==================================================
        # GRAPH SETTINGS
        # ==================================================

        dot.attr(
            rankdir="LR",
            dpi="220",
            bgcolor="white",
            splines="true",
            nodesep="0.7",
            ranksep="0.8"
        )

        # ==================================================
        # NODE STYLE
        # ==================================================

        dot.attr(
            "node",
            shape="circle",
            style="filled",
            fillcolor="#F8FAFC",
            color="#2563EB",
            fontname="Arial",
            fontsize="12",
            penwidth="2",
            width="0.8",
            height="0.8"
        )

        # ==================================================
        # EDGE STYLE
        # ==================================================

        dot.attr(
            "edge",
            color="#475569",
            fontname="Arial",
            fontsize="11",
            arrowsize="0.8"
        )

        # ==================================================
        # START ARROW
        # ==================================================

        dot.node("", shape="none")
        dot.edge("", start_state)

        # ==================================================
        # STATES
        # ==================================================

        for state in states:

            if state == start_state:

                dot.node(
                    state,
                    shape="doublecircle" if state in final_states else "circle",
                    fillcolor="#DCFCE7",
                    color="#16A34A",
                    penwidth="2.5"
                )

            elif state in final_states:

                dot.node(
                    state,
                    shape="doublecircle",
                    fillcolor="#DBEAFE",
                    color="#2563EB",
                    penwidth="2.5"
                )

            else:

                dot.node(
                    state,
                    shape="circle"
                )

        # ==================================================
        # MERGE LABELS
        # Works for BOTH DFA and NFA
        # ==================================================

        merged_edges = {}

        for (current, symbol), destination in transitions.items():

            # -------------------------
            # DFA
            # -------------------------
            if isinstance(destination, str):

                key = (current, destination)

                if key not in merged_edges:
                    merged_edges[key] = []

                merged_edges[key].append(symbol)

            # -------------------------
            # NFA
            # -------------------------
            else:

                for nxt in destination:

                    key = (current, nxt)

                    if key not in merged_edges:
                        merged_edges[key] = []

                    merged_edges[key].append(symbol)

        # ==================================================
        # DRAW EDGES
        # ==================================================

        for (current, nxt), labels in merged_edges.items():

            dot.edge(
                current,
                nxt,
                label=",".join(sorted(labels))
            )

        # ==================================================
        # OUTPUT DIRECTORY
        # ==================================================

        os.makedirs(
            "static/images",
            exist_ok=True
        )

        # ==================================================
        # RENDER
        # ==================================================

        dot.render(
            filename="dfa",
            directory="static/images",
            cleanup=True
        )

        return "images/dfa.png"