from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)


def check_winner(board):
    combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # filas
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columnas
        [0, 4, 8], [2, 4, 6]            # diagonales
    ]
    for combo in combos:
        a, b, c = combo
        if board[a] == board[b] == board[c] and board[a] != '':
            return board[a]  # 'X' o 'O'
    if '' not in board:
        return 'Empate'
    return None


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/move', methods=['POST'])
def move():
    board = request.json['board']
    winner = check_winner(board)
    if winner:
        return jsonify({'board': board, 'winner': winner})

    empty = [i for i, cell in enumerate(board) if cell == '']
    if empty:
        comp_move = random.choice(empty)
        board[comp_move] = 'O'

    winner = check_winner(board)
    return jsonify({'board': board, 'winner': winner})


if __name__ == '__main__':
    app.run(debug=True)
