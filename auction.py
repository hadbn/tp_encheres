"""# pylint: disable=missing-docstring

from itertools import count

# CLI = Command Line Interface
from utils import Cli


class Auction():
    auction_type = None

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()

    def play(self):
        self.cli.display(f'Started auction of type: {self.auction_type}')
        opening_bid = self.ask_opening_bid()
        bidders = self.ask_bidders()
        winner, standing_bid = self.collect_bids(opening_bid, bidders)
        self.display_winner(winner, standing_bid)

    def ask_opening_bid(self):
        opening_bid = self.cli.prompt('Please enter the amount for the opening bid:')
        opening_bid = int(opening_bid)
        self.cli.display(f"Opening bid is: {opening_bid}")
        return opening_bid

    def ask_bidders(self):
        bidders = []
        for index in count(1):
            bidder = self.cli.prompt(f"Enter name for bidder {index} (enter nothing to move on):")
            if not bidder:
                break
            bidders.append(bidder)
        self.cli.display(f"\nBidders are: {', '.join(bidders)}\n")
        return bidders

    def ask_bid(self, bidder, opening_bid, standing_bid):

        bid = self.cli.prompt(self.bid_message(bidder, opening_bid, standing_bid))
        if not bid:
            return None
        return int(bid)

    def collect_bids(self, opening_bid, bidders):
        standing_bid = opening_bid
        winner = None
        for _ in count(1):
            someone_bid = False

            for bidder in bidders:
                bid = self.ask_bid(bidder, opening_bid, standing_bid)
                if bid is None:
                    continue
                if bid > standing_bid:
                    standing_bid = bid
                    winner = bidder
                    someone_bid = True

            if self.is_finished(someone_bid):
                break
        return winner, standing_bid

    def display_winner(self, winner, standing_bid):
        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {winner}. Winning bid is {standing_bid}.")

    def bid_message(self, bidder, opening_bid, standing_bid):
        raise NotImplementedError

    def is_finished(self, someone_bid):
        raise NotImplementedError"""

# pylint: disable=missing-docstring

from itertools import count

# CLI = Command Line Interface
from utils import Cli


class Auction():
    auction_type = None

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()
        self.opening_bid = None
        self.standing_bid = None
        self.winner = None

#Le déroulé est le même pour toutes les ventes, ce qui change est dans bid_message, is_finished, process_bid, final_price
    def play(self):
        self.cli.display(f'Started auction of type: {self.auction_type}')
        opening_bid = self.ask_opening_bid()
        bidders = self.ask_bidders()
        winner, price = self.collect_bids(opening_bid, bidders)
        self.display_winner(winner, price)

    def ask_opening_bid(self):
        opening_bid = self.cli.prompt('Please enter the amount for the opening bid:')
        opening_bid = int(opening_bid)
        self.cli.display(f"Opening bid is: {opening_bid}")
        return opening_bid


    def ask_bidders(self):
        bidders = []
        for index in count(1):
            bidder = self.cli.prompt(
                f"Enter name for bidder {index} (enter nothing to move on):"
            )
            if not bidder:
                break
            bidders.append(bidder)
        self.cli.display(f"\nBidders are: {', '.join(bidders)}\n")
        return bidders

#Le texte affiché dépend du type de vente
    def ask_bid(self, bidder):
        message = self.bid_message(bidder, self.opening_bid, self.standing_bid)
        bid = self.cli.prompt(message)
        if not bid:
            return None
        return int(bid)

#Renvoie True si l'enchère bat strictement la meilleure
    def process_bid(self, bidder, bid):
        if bid > self.standing_bid:
            self.standing_bid = bid
            self.winner = bidder
            return True
        return False

#Chaque round chaque participe
    def play_round(self, bidders):
        someone_bid = False
        for bidder in bidders:
            bid = self.ask_bid(bidder)
            if bid is None:
                continue
            if self.process_bid(bidder, bid):
                someone_bid = True
        return someone_bid

#On refait des tours jusqu'à ce que is_finished dise stop
    def collect_bids(self, opening_bid, bidders):
        self.opening_bid = opening_bid
        self.standing_bid = opening_bid
        self.winner = None
        for _ in count(1):
            someone_bid = self.play_round(bidders)
            if self.is_finished(someone_bid):
                break
        return self.winner, self.final_price()

    def final_price(self):
        return self.standing_bid

    def display_winner(self, winner, price):
        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {winner}. Winning bid is {price}.")


#Les deux méthodes sont à faire dans chaque classe fille

    def bid_message(self, bidder, opening_bid, standing_bid):
        raise NotImplementedError

    def is_finished(self, someone_bid):
        raise NotImplementedError
