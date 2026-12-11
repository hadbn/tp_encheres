# pylint: disable=missing-docstring

from itertools import count

from utils import Cli


"""class EnglishAuction():

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()

    def play(self):
        self.cli.display('Started auction of type: English')
        opening_bid = self.cli.prompt('Please enter the amount for the opening bid:')
        opening_bid = int(opening_bid)
        self.cli.display(f"Opening bid is: {opening_bid}")

        bidders = []
        for index in count(1):
            bidder = self.cli.prompt(
                f"Enter name for bidder {index} (enter nothing to move on):"
            )
            if not bidder:
                break
            bidders.append(bidder)
        self.cli.display(f"\nBidders are: {', '.join(bidders)}\n")

        standing_bid = opening_bid
        winner = None
        for _ in count(1):
            someone_bid = False

            for bidder in bidders:
                bid = self.cli.prompt(
                    f"Standing bid is {standing_bid}. {bidder} bids:")
                if not bid:
                    continue
                bid = int(bid)
                if bid > standing_bid:
                    standing_bid = bid
                    winner = bidder
                    someone_bid = True

            if not someone_bid:
                break

        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {winner}. Winning bid is {standing_bid}.")


if __name__ == "__main__":
    auction = EnglishAuction()
    auction.play()"""

from auction import Auction


class EnglishAuction(Auction):
    auction_type = 'English'
#Tout le monde voit la meilleure enchère
    def bid_message(self, bidder, opening_bid, standing_bid):
        return f"Standing bid is {standing_bid}. {bidder} bids:"
    
#On s'arrête quand personne n'a sur-enchéri pendant le tour
    def is_finished(self, someone_bid):
        return not someone_bid


if __name__ == "__main__":
    auction = EnglishAuction()
    auction.play()