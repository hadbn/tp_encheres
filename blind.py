# pylint: disable=missing-docstring

from itertools import count

# CLI = Command Line Interface
from utils import Cli
from auction import Auction


class BlindAuction(Auction):

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()
        super().__init__('Blind', cli=cli)

    def play(self):
        opening_bid,bidders=self.set_auction()

        # Collect bids
        standing_bid = opening_bid
        winner = None
        standing_bid, winner, _ = self.play_tour(standing_bid,opening_bid,bidders,winner)

        # Display winner
        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {winner}. Winning bid is {standing_bid}.")


if __name__ == "__main__":
    auction = BlindAuction()
    auction.play()
