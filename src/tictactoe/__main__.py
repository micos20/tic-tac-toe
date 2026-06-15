"""Package entry point so ``python -m tictactoe`` starts a game session.

# @relation(FUN-1, scope=file)
# @relation(INT-1, scope=file)
"""

from .game_controller import main

if __name__ == "__main__":
    main()
