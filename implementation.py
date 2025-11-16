
from collections import deque
import random
from typing import Tuple, Optional

class WarGame:
    "
    War card game simplified (no suits significance).

    Rules implemented:
    - Deck of 52 cards: values 2..14 (Ace=14) x4 suits.
    - Deck is shuffled and split evenly between two players.
    - Each round both players play top card; higher card wins both and places at bottom.
    - On tie ('war'): each player places three cards face-down and one face-up (if possible).
      The face-up cards are compared; winner takes all the cards on table.
    - If a player cannot continue a war (not enough cards), they lose.
    - The game stops after max_rounds to avoid infinite loops.
    ""

    def __init__(self, seed: Optional[int]=None):
        self.seed = seed
        if seed is not None:
            random.seed(seed)
        self.p1 = deque()
        self.p2 = deque()
        self._create_and_deal()

    def _create_and_deal(self):
        deck = [v for v in range(2,15) for _ in range(4)]
        random.shuffle(deck)
        # deal alternating
        self.p1 = deque(deck[0::2])
        self.p2 = deque(deck[1::2])

    def _collect_table(self, table, winner_deck: deque):
        # winner_deck gets table in order: winner's played first then opponent's, keeping play order
        for card in table:
            winner_deck.append(card)

    def _play_war(self, table):
        # perform war resolution, returns winner: 1 or 2 or 0 (draw/incomplete)
        while True:
            # each player must put 3 face-down and 1 face-up (4 cards) if possible
            need = 4
            if len(self.p1) < need:
                return 2  # p1 cannot continue -> p2 wins
            if len(self.p2) < need:
                return 1
            # each puts 3 face-down
            for _ in range(3):
                table.append(self.p1.popleft())
                table.append(self.p2.popleft())
            # face-up
            c1 = self.p1.popleft()
            c2 = self.p2.popleft()
            table.append(c1); table.append(c2)
            if c1 > c2:
                return 1
            elif c2 > c1:
                return 2
            else:
                # another war; loop again
                continue

    def play_round(self) -> Optional[int]:
        if not self.p1:
            return 2
        if not self.p2:
            return 1
        table = []
        c1 = self.p1.popleft()
        c2 = self.p2.popleft()
        table.extend([c1, c2])
        if c1 > c2:
            # p1 wins round
            self.p1.extend(table)
            return 1
        elif c2 > c1:
            self.p2.extend(table)
            return 2
        else:
            # war
            winner = self._play_war(table)
            if winner == 1:
                self.p1.extend(table)
            elif winner == 2:
                self.p2.extend(table)
            return winner

    def play(self, max_rounds: int = 10000) -> Tuple[int,int]:
        """Play until one wins or max_rounds reached.
        Returns (winner, rounds_played). winner: 1,2,0 (0=draw due to limit).
        """
        rounds = 0
        while rounds < max_rounds and self.p1 and self.p2:
            self.play_round()
            rounds += 1
        if not self.p1:
            return 2, rounds
        if not self.p2:
            return 1, rounds
        return 0, rounds

if __name__ == '__main__':
    g = WarGame(seed=42)
    winner, rounds = g.play(10000)
    print(f'Winner: {winner}, rounds: {rounds}')
