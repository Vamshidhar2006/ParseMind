from flask import Flask, render_template, request
from algorithms.dfa import parse_transitions, simulate_dfa

app = Flask(__name__)

# ===========================
# HOME
# ===========================

@app.route("/")
def home():
    return render_template("home.html")


# ===========================
# AUTOMATA
# ===========================

@app.route("/simulator")
def simulator():
    return render_template("simulator.html")


@app.route("/converter")
def converter():
    return render_template("converter.html")


# ===========================
# GRAMMAR
# ===========================

@app.route("/grammar")
def grammar():
    return render_template("grammar.html")


# ===========================
# COMPILER
# ===========================

@app.route("/parser")
def parser():
    return render_template("parser.html")


# ===========================
# AI ASSISTANT
# ===========================

@app.route("/practice")
def practice():
    return render_template("practice.html")


# ===========================
# ABOUT
# ===========================

@app.route("/about")
def about():
    return render_template("about.html")


# ===========================
# DFA MODULE
# ===========================
@app.route("/dfa", methods=["GET", "POST"])
def dfa():

    result = None
    path = None

    if request.method == "POST":

        states = request.form["states"].split(",")

        alphabet = request.form["alphabet"].split(",")

        start = request.form["start"].strip()

        final = request.form["final"].split(",")

        transition_text = request.form["transitions"]

        input_string = request.form["string"]

        transitions = parse_transitions(transition_text)

        accepted, path, result = simulate_dfa(
            states,
            alphabet,
            start,
            final,
            transitions,
            input_string
        )

    return render_template(
        "dfa.html",
        result=result,
        path=path
    )

# ===========================
# NFA MODULE
# ===========================

@app.route("/nfa")
def nfa():
    return "<h1>NFA Simulator Coming Soon</h1>"


# ===========================
# ε-NFA MODULE
# ===========================

@app.route("/epsilon-nfa")
def epsilon_nfa():
    return "<h1>Epsilon-NFA Simulator Coming Soon</h1>"


# ===========================
# REGEX MODULE
# ===========================

@app.route("/regex")
def regex():
    return "<h1>Regex → NFA Coming Soon</h1>"


# ===========================
# FIRST & FOLLOW
# ===========================

@app.route("/first")
def first():
    return "<h1>FIRST Set Generator Coming Soon</h1>"


@app.route("/follow")
def follow():
    return "<h1>FOLLOW Set Generator Coming Soon</h1>"


# ===========================
# LEXER
# ===========================

@app.route("/lexer")
def lexer():
    return "<h1>Lexical Analyzer Coming Soon</h1>"


if __name__ == "__main__":
    app.run(debug=True)