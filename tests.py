
from implementation import WarGame
if __name__ == '__main__':
    # deterministic run
    g = WarGame(seed=123)
    winner, rounds = g.play(2000)
    print('Winner:', winner, 'Rounds:', rounds)
