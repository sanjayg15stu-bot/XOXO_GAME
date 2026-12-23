
from flask import Flask, render_template_string, request, redirect, url_for, session
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "development-secret-key")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>XOXO Game</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial;
            background: #151525;
            color: white;
            text-align: center;
            padding: 30px;
        }

        h1 { color: #00e5ff; }

        .board {
            display: grid;
            grid-template-columns: repeat(3, 90px);
            gap: 8px;
            justify-content: center;
            margin: 25px auto;
        }

        .cell {
            width: 90px;
            height: 90px;
            font-size: 35px;
            font-weight: bold;
            border: none;
            border-radius: 12px;
            background: #292943;
            color: white;
            cursor: pointer;
        }

        .cell:disabled {
            cursor: not-allowed;
            opacity: 1;
        }

        .reset {
            background: #00bcd4;
            color: black;
            padding: 12px 25px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 16px;
        }

        .status { font-size: 20px; }
    </style>
</head>

<body>

    <h1>❌ XOXO GAME ⭕</h1>

    <p class="status">{{ status }}</p>

    <form method="POST" action="/move">
        <div class="board">
            {% for i in range(9) %}
                <button class="cell"
                        type="submit"
                        name="cell"
                        value="{{ i }}"
                        {% if board[i] != "" or game_over %}disabled{% endif %}>
                    {{ board[i] }}
                </button>
            {% endfor %}
        </div>
    </form>

    <form method="POST" action="/reset">
        <button class="reset">Restart Game</button>
    </form>

</body>
</html>
"""


def check_winner(board):

    combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in combinations:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]

    return None


@app.route("/")
def home():

    board = session.get("board", [""] * 9)
    turn = session.get("turn", "X")
    winner = check_winner(board)

    if winner:
        status = f"🎉 Player {winner} Wins!"
        game_over = True

    elif "" not in board:
        status = "🤝 Match Draw!"
        game_over = True

    else:
        status = f"Player {turn}'s Turn"
        game_over = False

    return render_template_string(
        HTML,
        board=board,
        status=status,
        game_over=game_over
    )


@app.route("/move", methods=["POST"])
def move():

    board = session.get("board", [""] * 9)
    turn = session.get("turn", "X")

    try:
        index = int(request.form["cell"])
    except (ValueError, KeyError):
        return redirect(url_for("home"))

    if not 0 <= index < 9:
        return redirect(url_for("home"))

    if check_winner(board) is None and "" in board and board[index] == "":
        board[index] = turn

        session["board"] = board

        if check_winner(board) is None and "" in board:
            session["turn"] = "O" if turn == "X" else "X"

    return redirect(url_for("home"))


@app.route("/reset", methods=["POST"])
def reset():

    session["board"] = [""] * 9
    session["turn"] = "X"

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
