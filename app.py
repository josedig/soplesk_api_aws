from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
                                      
@app.route("/root")
def fn_root():
    return "<p>Este es mi endpoint root</p>"

@app.route("/test")
def fn_test():
    return jsonify({
        "payload": "Este es mi endpoint test"
    })

@app.route("/info")
def fn_info():
    return jsonify({
        "payload": "Es un server con flask framework y ec2 de aws"
    })