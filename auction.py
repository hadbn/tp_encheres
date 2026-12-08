
from itertools import count
from utils import Cli

class Auction():

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()

    def opening(self):
        # Input opening bid
        self.cli.display('Started auction')
        opening_bid = self.cli.prompt('Please enter the amount for the opening bid:')
        opening_bid = int(opening_bid)
        self.cli.display(f"Opening bid is: {opening_bid}")

    def bidders(self):
        # Input bidders
        bidders = []
        for index in count(1):
            bidder = self.cli.prompt(f"Enter name for bidder {index} (enter nothing to move on):")
            if not bidder:
                break
            bidders.append(bidder)
        self.cli.display(f"\nBidders are: {', '.join(bidders)}\n")

        
    def winner(self):
        # Display winner
        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {winner}. Winning bid is {standing_bid}.")


