import chess
import chess.pgn
import io
import requests

# Fetch daily puzzle
url = "https://lichess.org/api/puzzle/daily"
data = requests.get(url).json()
pgn_text = data["game"]["pgn"]
initial_ply = data["puzzle"]["initialPly"]
solution_moves = data["puzzle"]["solution"]

# Parse game PGN
game = chess.pgn.read_game(io.StringIO(pgn_text))
board = game.board()

# Convert mainline moves to a list
moves = list(game.mainline_moves())

# Apply moves up to puzzle start
for i in range(initial_ply):
    board.push(moves[i])

# Print board and solution
print(board)           # ASCII board at puzzle start
print("FEN:", board.fen())
print("Solution:", solution_moves)
