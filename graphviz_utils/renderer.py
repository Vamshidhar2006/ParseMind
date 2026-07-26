# graphviz_utils/renderer.py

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
        Generates a professional DFA graph.

        Features
        --------
        ✔ Left-to-right layout
        ✔ Green start state
        ✔ Double circle final states
        ✔ Curved edges
        ✔ Rounded nodes
        ✔ Better spacing
        ✔ High quality PNG
        """

        dot = Digraph(
            "DFA",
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

        dot.node(
            "",
            shape="none"
        )

        dot.edge(
            "",
            start_state
        )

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
        # MERGE MULTIPLE LABELS
        # Example:
        # q0 -> q1
        # 0
        # 1
        # becomes
        # 0,1
        # ==================================================

        merged_edges = {}

        for (current, symbol), nxt in transitions.items():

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
                label=",".join(labels)
            )

        # ==================================================
        # OUTPUT DIRECTORY
        # ==================================================

        os.makedirs(
            "static/images",
            exist_ok=True
        )

        # ==================================================
        # RENDER GRAPH
        # ==================================================

        dot.render(
            filename="dfa",
            directory="static/images",
            cleanup=True
        )

        return "images/dfa.png"