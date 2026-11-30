from ConnectState import ConnectState
from mcts import MCTS
from astar import ASTAR

def main():
    state = ConnectState()
    mcts = MCTS(state)
    astar = ASTAR(state)

    choice = 0

    while choice != 1 and choice != 2:
      print("Welcome to Connect Four!")
      print("First select which algorithm you want to play against:")
      print("1. A*")
      print("2. MCTS")
      choice = int(input("Enter your choice: "))

    while not state.game_over():
        print("Current state:")
        state.print()

        user_move = int(input("Enter a move: "))
        while user_move not in state.get_legal_moves():
            print("Illegal move")
            user_move = int(input("Enter a move: "))

        state.move(user_move)
        mcts.move(user_move)
        astar.move(user_move)

        state.print()

        if state.game_over():
            print("Player one won!")
            break

        print("Thinking...")

        if choice == 2:
          mcts.search(10)
          num_rollouts, run_time = mcts.statistics()
          print("Statistics: ", num_rollouts, "rollouts in", run_time, "seconds")
          move = mcts.best_move()

          print("MCTS chose move: ", move)

          state.move(move)
          mcts.move(move)
        else:
          move = astar.best_move(4) # To search until the end of the game, set depth to math.inf. Depth 4 is used to reduce the execution time
          print("Statistics: ", astar.run_time, "seconds")

          print("A* chose move: ", move)

          state.move(move)
          astar.move(move)

        if state.game_over():
            print("Current state:")
            state.print()

            print("Player two won!")
            break


if __name__ == "__main__":
    main()