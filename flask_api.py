from flask import Flask, request, jsonify

app = Flask(__name__)

users = {}


@app.route("/users/<int:user_id>", methods=["POST"])
def create_user(user_id):
    data = request.get_json()
    users[user_id] = data
    return jsonify({"msg": "User created", "user": users[user_id]})

@app.route("/users/<int:user_id>", methods=["GET"])
def read_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    data = request.get_json()
    users[user_id] = data
    return jsonify({"msg": "User updated", "user": users[user_id]})

@app.route("/users/<int:user_id>", methods=["PATCH"])
def patch_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    data = request.get_json()
    users[user_id].update(data)
    return jsonify({"msg": "User partially updated", "user": users[user_id]})

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    deleted = users.pop(user_id)
    return jsonify({"msg": "User deleted", "user": deleted})


if __name__ == "__main__":
    app.run(debug=True)



