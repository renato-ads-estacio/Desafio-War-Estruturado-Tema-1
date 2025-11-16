
from implementation import WarGame
import sys
seed = 42
if len(sys.argv) > 1:
    try:
        seed = int(sys.argv[1])
    except:
        pass
g = WarGame(seed=seed)
winner, rounds = g.play(5000)
print('Winner:', winner, 'Rounds:', rounds)
