# pylint: disable=missing-docstring
from itertools import count

# CLI = Command Line Interface
from utils import Cli

class Auction :
    def __init__(self, name, cli=None):
            self.cli = cli if cli else Cli()
            self.name = name

    # Input opening bid
    def set_auction(self):
        self.cli.display(f'Started auction of type: {self.name}')
        opening_bid = self.cli.prompt('Please enter the amount for the opening bid:')
        opening_bid = int(opening_bid)
        self.cli.display(f"Opening bid is: {opening_bid}")

        # Input bidders
        bidders = []
        for index in count(1):
            bidder = self.cli.prompt(
                f"Enter name for bidder {index} (enter nothing to move on):"
            )
            if not bidder:
                break
            bidders.append(bidder)
        self.cli.display(f"\nBidders are: {', '.join(bidders)}\n")
        return opening_bid, bidders

if __name__=='__main__':
    test=Auction('English')
    test.set_auction()