from flask import Flask, jsonify
import requests

app = Flask(__name__)

orders = {
    1: [{"order_id": 101, "item": "Book"}, {"order_id": 102, "item": "Pen"}],
    2: [{"order_id": 201, "item": "Laptop"}]
}

@app.route("/orders/<int:user_id>", methods=["GET"])
def get_orders(user_id):
    # Verifica se o usuário existe fazendo uma requisição ao User Service
    try:
        response = requests.get(f"http://users_service:5001/users/{user_id}")
        if response.status_code != 200:
            return jsonify({"error": "User not found"}), 404
    except requests.exceptions.ConnectionError as e:
        return jsonify({"error": f"Could not connect to User Service: {e}"}), 503

    user_orders = orders.get(user_id, [])
    return jsonify(user_orders)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
