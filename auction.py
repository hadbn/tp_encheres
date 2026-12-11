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

    def play_tour(self,standing_bid, opening_bid, bidders, winner):
        if self.name=='English':
            type_of_bid='Standing'
        elif self.name=='Blind':
            type_of_bid='Opening'
        
        nb_pass=0
        for bidder in bidders:
            if self.name=='English':
                bid = self.cli.prompt(
                    f"{type_of_bid} bid is {standing_bid}. {bidder} bids:"
                )

            elif self.name=='Blind':
                bid = self.cli.prompt(
                                    f"{type_of_bid} bid is {opening_bid}. {bidder} bids:"
                                )
            if bid is not None and bid!="":
                bid = int(bid)
                if bid > standing_bid:
                    standing_bid = bid
                    winner = bidder

            else :
                nb_pass+=1
                
        return standing_bid, winner, nb_pass

if __name__=='__main__':
    test=Auction('English')
    test.set_auction()