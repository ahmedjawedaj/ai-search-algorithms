import math
import time

class MathDuel:
    def __init__(self, start_number=16, allowed_moves=None):
        if allowed_moves is None:
            allowed_moves = [1, 2, 3]
        self.start_number = start_number
        self.allowed_moves = allowed_moves
        self.current_number = start_number
        self.player_turn = 1  # Player 1 starts (MAX)
        self.game_over = False
        self.winner = None
        self.move_history = []

    def reset(self):
        """Reset the game state."""
        self.current_number = self.start_number
        self.player_turn = 1
        self.game_over = False
        self.winner = None
        self.move_history = []

    def make_move(self, move):
        """TODO: Implement making a move.
        - Subtract `move` from current_number
        - Check if the game is over
        - Switch turns
        """

        if self.game_over:
            self.winner = "Player 1" if self.player_turn == 1 else "AI"
            return

        before = self.current_number
        self.current_number -= move

        self.move_history.append({
            "player": self.player_turn,
            "move": move,
            "before": before,
            "after": self.current_number,
        })

        if self.current_number <= 0:
            self.game_over = True
            self.winner = "Player 1" if self.player_turn == 1 else "AI"
            return

        self.player_turn = 2 if self.player_turn == 1 else 1


    def evaluate(self):
        """TODO: Implement evaluation function.
        Return:
          +1 if MAX wins
          -1 if MIN wins
           0 if game not over
        """

        if not self.game_over:
            return 0
        return 1 if self.winner == "Player 1" else -1

    def minimax(self, state, depth, is_maximizing, alpha=-math.inf, beta=math.inf):
        """TODO: Implement minimax with alpha-beta pruning.
        Arguments:
          - state: current number
          - depth: search depth
          - is_maximizing: True if MAX's turn, False if MIN's
        Return:
          Evaluation value for the state
        """
        if state <= 0:
            return -1 if is_maximizing else +1
        if depth == 0:
            return 0

        legal = [m for m in self.allowed_moves if 0 < m <= state]
        if not legal:
            return -1 if is_maximizing else +1

        if is_maximizing:
            best = -math.inf
            for m in legal:
                val = self.minimax(state - m, depth - 1, False, alpha, beta)
                best = max(best, val)
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
            return best
        else:
            best = math.inf
            for m in legal:
                val = self.minimax(state - m, depth - 1, True, alpha, beta)
                best = min(best, val)
                beta = min(beta, best)
                if beta <= alpha:
                    break
            return best

    def get_best_move(self, depth=None):
        """TODO: Use minimax to find the best move for the current player."""

        state = self.current_number
        if depth is None:
            depth = state

        legal = [m for m in self.allowed_moves if 0 < m <= state]
        if not legal:
            return None

        is_max = (self.player_turn == 1)

        best_move = None
        best_val = -math.inf if is_max else math.inf

        for m in sorted(legal):
            val = self.minimax(state - m, depth - 1, not is_max)
            if (is_max and val > best_val) or (not is_max and val < best_val):
                best_val, best_move = val, m

        return best_move

    def print_game_state(self):
        """Print the current state of the game."""
        player_name = "Player 1" if self.player_turn == 1 else "AI"
        role = "MAX" if self.player_turn == 1 else "MIN"
        print(f"\nCurrent number: {self.current_number}")
        print(f"{player_name}'s turn ({role})")
        print(f"Allowed moves: {[m for m in self.allowed_moves if m <= self.current_number]}")
        if self.game_over:
            print(f"Game over! {player_name} wins!")

