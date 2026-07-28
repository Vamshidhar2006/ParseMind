from flask import Flask, render_template, request, session, redirect, url_for
from graphviz_utils.renderer import GraphRenderer
from algorithms.dfa import parse_transitions, simulate_dfa
from algorithms.nfa import (
    parse_transitions as parse_nfa_transitions,
    simulate_nfa
)

import os
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

renderer = GraphRenderer()

# ==========================================================
# HOME PAGES
# ==========================================================

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/simulator")
def simulator():
    return render_template("simulator.html")


@app.route("/converter")
def converter():
    return render_template("converter.html")


@app.route("/grammar")
def grammar():
    return render_template("grammar.html")


@app.route("/parser")
def parser():
    return render_template("parser.html")


@app.route("/practice")
def practice():
    return render_template("practice.html")


@app.route("/about")
def about():
    return render_template("about.html")


# ==========================================================
# RESET DFA
# ==========================================================

@app.route("/dfa/reset", methods=["POST"])
def reset_dfa():

    session.pop("dfa_data", None)
    session.pop("history", None)

    image = os.path.join("static", "images", "dfa.png")

    if os.path.exists(image):
        try:
            os.remove(image)
        except Exception:
            pass

    return redirect(url_for("dfa"))


# ==========================================================
# RESET NFA
# ==========================================================

@app.route("/nfa/reset", methods=["POST"])
def reset_nfa():

    session.pop("nfa_data", None)
    session.pop("nfa_history", None)

    image = os.path.join("static", "images", "dfa.png")

    if os.path.exists(image):
        try:
            os.remove(image)
        except Exception:
            pass

    return redirect(url_for("nfa"))

# ==========================================================
# DFA SIMULATOR
# ==========================================================

@app.route("/dfa", methods=["GET", "POST"])
def dfa():

    dfa_data = session.get("dfa_data")
    history = session.get("history", [])

    result = None
    path = None
    image_path = None

    # ------------------------------------------------------
    # BUILD DFA
    # ------------------------------------------------------

    if request.method == "POST" and request.form.get("action") == "build":

        states = [
            x.strip()
            for x in request.form["states"].split(",")
            if x.strip()
        ]

        alphabet = [
            x.strip()
            for x in request.form["alphabet"].split(",")
            if x.strip()
        ]

        start = request.form["start"].strip()

        final = [
            x.strip()
            for x in request.form["final"].split(",")
            if x.strip()
        ]

        transition_text = request.form["transitions"]

        transitions = parse_transitions(
            transition_text
        )

        image_path = renderer.render_dfa(
            states,
            start,
            final,
            transitions
        )

        session["dfa_data"] = {
            "states": states,
            "alphabet": alphabet,
            "start": start,
            "final": final,
            "transition_text": transition_text
        }

        session["history"] = []

        dfa_data = session["dfa_data"]
        history = []

    # ------------------------------------------------------
    # TEST STRING
    # ------------------------------------------------------

    elif request.method == "POST" and request.form.get("action") == "test":

        dfa_data = session.get("dfa_data")

        if dfa_data:

            string = request.form["string"].strip()

            transitions = parse_transitions(
                dfa_data["transition_text"]
            )

            accepted, path, result = simulate_dfa(
                dfa_data["states"],
                dfa_data["alphabet"],
                dfa_data["start"],
                dfa_data["final"],
                transitions,
                string
            )

            history.append({
                "string": string,
                "accepted": accepted,
                "result": result,
                "path": " → ".join(path)
            })

            session["history"] = history

            image_path = renderer.render_dfa(
                dfa_data["states"],
                dfa_data["start"],
                dfa_data["final"],
                transitions
            )

    elif dfa_data:

        image_path = "static/images/dfa.png"

    return render_template(
        "dfa.html",
        dfa=dfa_data,
        history=history,
        result=result,
        path=path,
        image_path=image_path
    )
    # ==========================================================
# NFA SIMULATOR
# ==========================================================

@app.route("/nfa", methods=["GET", "POST"])
def nfa():

    nfa_data = session.get("nfa_data")
    history = session.get("nfa_history", [])

    result = None
    path = None
    image_path = None

    # ------------------------------------------------------
    # BUILD NFA
    # ------------------------------------------------------

    if request.method == "POST" and request.form.get("action") == "build":

        states = [
            x.strip()
            for x in request.form["states"].split(",")
            if x.strip()
        ]

        alphabet = [
            x.strip()
            for x in request.form["alphabet"].split(",")
            if x.strip()
        ]

        start = request.form["start"].strip()

        final = [
            x.strip()
            for x in request.form["final"].split(",")
            if x.strip()
        ]

        transition_text = request.form["transitions"]

        transitions = parse_nfa_transitions(
            transition_text
        )

        image_path = renderer.render_dfa(
            states,
            start,
            final,
            transitions
        )

        session["nfa_data"] = {
            "states": states,
            "alphabet": alphabet,
            "start": start,
            "final": final,
            "transition_text": transition_text
        }

        session["nfa_history"] = []

        nfa_data = session["nfa_data"]
        history = []

    # ------------------------------------------------------
    # TEST STRING
    # ------------------------------------------------------

    elif request.method == "POST" and request.form.get("action") == "test":

        if nfa_data:

            string = request.form["string"].strip()

            transitions = parse_nfa_transitions(
                nfa_data["transition_text"]
            )

            accepted, path, result = simulate_nfa(
                nfa_data["states"],
                nfa_data["alphabet"],
                nfa_data["start"],
                nfa_data["final"],
                transitions,
                string
            )

            history.append({
                "string": string,
                "accepted": accepted,
                "result": result,
                "path": " → ".join(path)
            })

            session["nfa_history"] = history

            image_path = renderer.render_dfa(
                nfa_data["states"],
                nfa_data["start"],
                nfa_data["final"],
                transitions
            )

    elif nfa_data:

        image_path = "static/images/dfa.png"

    return render_template(
        "nfa.html",
        nfa=nfa_data,
        history=history,
        result=result,
        path=path,
        image_path=image_path
    )
# ==========================================================
# EPSILON NFA
# ==========================================================

@app.route("/epsilon-nfa")
def epsilon_nfa():
    return "<h1>Epsilon NFA Coming Soon</h1>"


# ==========================================================
# REGEX TO NFA
# ==========================================================

@app.route("/regex")
def regex():
    return "<h1>Regex → NFA Coming Soon</h1>"


# ==========================================================
# FIRST SET
# ==========================================================

@app.route("/first")
def first():
    return "<h1>FIRST Set Generator Coming Soon</h1>"


# ==========================================================
# FOLLOW SET
# ==========================================================

@app.route("/follow")
def follow():
    return "<h1>FOLLOW Set Generator Coming Soon</h1>"


# ==========================================================
# LEXICAL ANALYZER
# ==========================================================

@app.route("/lexer")
def lexer():
    return "<h1>Lexical Analyzer Coming Soon</h1>"


# ==========================================================
# MAIN
# ==========================================================

if __name__ == "__main__":
    app.run(debug=True)
    