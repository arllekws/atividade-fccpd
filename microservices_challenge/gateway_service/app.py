from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

@app.route("/api/users", defaults={'user_id': None}, methods=['GET'])
@app.route("/api/users/<int:user_id>", methods=['GET'])
def users_proxy(user_id):
    if user_id is None:
        response = requests.get("http://users_service:5001/users")
    else:
        response = requests.get(f"http://users_service:5001/users/{user_id}")
    return jsonify(response.json()), response.status_code

@app.route("/api/orders/<int:user_id>", methods=['GET'])
def orders_proxy(user_id):
    response = requests.get(f"http://orders_service:5002/orders/{user_id}")
    return jsonify(response.json()), response.status_code

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
