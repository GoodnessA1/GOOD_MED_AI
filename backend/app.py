from flask import Flask, request, render_template, session

app = Flask(__name__)

@app.route("/case", methods=["GET"])
def new_case():
    # TODO: call agent to generate a case based on weak topics
    pass

@app.route("/answer", methods=["POST"])
def submit_answer():
    # TODO: grade via agent, log via monitor/logger.py, returns feedback
    pass