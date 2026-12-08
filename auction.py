from itertools import count

from utils import Cli

class Auction():

    def __init__(self, cli=None):
            self.cli = cli if cli else Cli()
    
    def play(self):
        
        
    def starting(self,type_of_bid):
        # Input opening bid
        self.cli.display(f'Started auction of type: {type_of_bid}')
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
    
        # Collect bids
        standing_bid = opening_bid
        new_round = True
        while new_round:
            new_round = False
            for bidder in bidders:
                bid = self.cli.prompt(
                    f"Opening bid is {standing_bid}. {bidder} bids:"
                )
                if bid != '':
                    bid = int(bid)
                else:
                    bid = -1
                if bid > standing_bid:
                    standing_bid = bid
                    winner = bidder
                    new_round = True
    
        # Display winner
        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {winner}. Winning bid is {standing_bid}.")
    
    
if __name__ == "__main__":
    auction = EnglishAuction()
    auction.play()
