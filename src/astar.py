from ConnectState import ConnectState
from copy import deepcopy
import math
import time

from meta import GameMeta


rows = GameMeta.ROWS
cols = GameMeta.COLS

class ASTAR:
  def __init__(self, state=ConnectState()):
      self.root_state = deepcopy(state)
      self.run_time = 0
 
  def evaluate(self, board):
      score = 0
      # Calculate bonus for the player
      player = self.root_state.to_play
      bonus = 16 if player == GameMeta.PLAYERS['one'] else -16
      # Evaluate horizontal segments
      for r in range(rows):
          for c in range(cols - 3):
              score += self.evaluate_segment(board[r][c:c + 4])
      # Evaluate vertical segments
      for r in range(rows - 3):
          for c in range(cols):
              score += self.evaluate_segment([board[r + i][c] for i in range(4)])
      # Evaluate positive and negative diagonal segments
      for r in range(rows - 3):
          for c in range(cols - 3):
              score += self.evaluate_segment([board[r + i][c + i] for i in range(4)])
              score += self.evaluate_segment([board[r + 3 - i][c + i] for i in range(4)])
      
      return score + bonus

  # Evaluate a segment according to the rules for evaluating segments
  def evaluate_segment(self, segment):
      if segment.count(GameMeta.PLAYERS['one']) == 4:
          return 512
      if segment.count(GameMeta.PLAYERS['two']) == 4:
          return -512
      if segment.count(GameMeta.PLAYERS['one']) == 3 and segment.count(GameMeta.PLAYERS['two']) == 0:
          return 50
      if segment.count(GameMeta.PLAYERS['one']) == 2 and segment.count(GameMeta.PLAYERS['two']) == 0:
          return 10
      if segment.count(GameMeta.PLAYERS['one']) == 1 and segment.count(GameMeta.PLAYERS['two']) == 0:
          return 1
      if segment.count(GameMeta.PLAYERS['one']) == 0 and segment.count(GameMeta.PLAYERS['two']) == 1:
          return -1
      if segment.count(GameMeta.PLAYERS['one']) == 0 and segment.count(GameMeta.PLAYERS['two']) == 2:
          return -10
      if segment.count(GameMeta.PLAYERS['one']) == 0 and segment.count(GameMeta.PLAYERS['two']) == 3:
          return -50
      return 0
  
  def a_star(self, state, depth):
      # Ending condition
      if depth == 0 or state.game_over():
          return self.evaluate(state.board)
      
      if state.to_play == GameMeta.PLAYERS['one']:
          # Maximize result for human player 
          max_eval = -math.inf
          for move in state.get_legal_moves():
              temp_state = deepcopy(state)
              state.move(move)
              eval = self.a_star(state, depth - 1)
              state = temp_state
              max_eval = max(max_eval, eval)
          return max_eval
      else: 
          # Minimize result for AI player
          min_eval = math.inf
          for move in state.get_legal_moves():
              temp_state = deepcopy(state)
              state.move(move)
              eval = self.a_star(state, depth - 1)
              state = temp_state
              min_eval = min(min_eval, eval)
          return min_eval
      
  def best_move(self, depth):
      start_time = time.process_time()

      best = GameMeta.INF
      best_move = None
      for move in self.root_state.get_legal_moves():
          state = deepcopy(self.root_state)
          state.move(move)
          eval = self.a_star(state, depth)
          if eval < best: # We want the minimum value for the AI player ('O')
              best = eval
              best_move = move

      self.run_time = time.process_time() - start_time
      
      return best_move  

  def move(self, move):
      self.root_state.move(move)

  def statistics(self):
      return self.run_time