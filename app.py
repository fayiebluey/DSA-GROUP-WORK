from flask import Flask, render_template, request
from graph import FriendGraph

app = Flask(__name__)

# Create Network
network = FriendGraph()

# Sample Data
network.add_friendship_with_history("John", "Mary")
network.add_friendship_with_history("John", "Peter")
network.add_friendship_with_history("Mary", "Sarah")
network.add_friendship_with_history("Peter", "Sarah")
network.add_friendship_with_history("Mary", "David")


# -----------------------------
# HOME PAGE
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# VIEW NETWORK
# -----------------------------
@app.route("/network")
def network_page():
    return render_template(
        "network.html",
        graph=network.graph
    )


# -----------------------------
# ADD FRIENDSHIP
# -----------------------------
@app.route("/add_friendship", methods=["POST"])
def add_friendship():

    user1 = request.form["user1"]
    user2 = request.form["user2"]

    network.add_friendship_with_history(user1, user2)

    return render_template(
        "network.html",
        graph=network.graph
    )


# -----------------------------
# FRIEND RECOMMENDATIONS
# -----------------------------
@app.route("/recommend", methods=["POST"])
def recommend():

    user = request.form["user"]

    recommendations = network.recommend_friends_heap(user)

    return render_template(
        "recommendations.html",
        user=user,
        recommendations=recommendations
    )


# -----------------------------
# UNDO LAST FRIENDSHIP
# -----------------------------
@app.route("/undo")
def undo():

    network.undo_last_action()

    return render_template(
        "network.html",
        graph=network.graph
    )


# -----------------------------
# SEARCH PAGE
# -----------------------------
@app.route("/search")
def search_page():
    return render_template("search.html")


# -----------------------------
# SEARCH USER
# -----------------------------
@app.route("/search_user", methods=["POST"])
def search_user():

    user = request.form["user"]

    found = network.binary_search_user(user)

    return render_template(
        "search_result.html",
        user=user,
        found=found
    )


# -----------------------------
# BFS PAGE
# -----------------------------
@app.route("/bfs")
def bfs_page():
    return render_template("bfs.html")


# -----------------------------
# RUN BFS
# -----------------------------
@app.route("/run_bfs", methods=["POST"])
def run_bfs():

    start_user = request.form["user"]

    if start_user not in network.graph:
        return render_template(
            "bfs_result.html",
            user=start_user,
            traversal=["User not found"]
        )

    visited = []
    queue = [start_user]
    seen = {start_user}

    while queue:
        current = queue.pop(0)
        visited.append(current)

        for friend in network.graph[current]:
            if friend not in seen:
                seen.add(friend)
                queue.append(friend)

    return render_template(
        "bfs_result.html",
        user=start_user,
        traversal=visited
    )


# -----------------------------
# START APPLICATION
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)