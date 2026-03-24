from flask import Flask, request, jsonify

app= Flask(__name__)

@app.route("/") #simple Get request
def home():
    return "<h1> Karibu Sana<h1>"

@app.route("/greet/<name>") #GET request with URL parameter
def greet(name):
    return f"<h2>Habari, {name}! <h2>"

@app.route("/api/greet", methods=["POST"]) #POST request handling form data
def api_greet():
    data=request.json
    name=data.get('name', 'Friend')
    return jsonify({"message": f"Habari,{name}!", "status":"Mafanikio"})


if __name__ == "__main__":
    app.run(debug=True, port=5001)