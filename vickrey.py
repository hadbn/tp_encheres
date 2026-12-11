# pylint: disable=missing-docstring

from auction import Auction


class VickreyAuction(Auction):
    auction_type = 'Vickrey'

#On garde le init de Auction et on ajoute notre variable
    def __init__(self, cli=None):
        super().__init__(cli)
        self.second_bid = None

#À l'aveugle
    def bid_message(self, bidder, opening_bid, standing_bid):
        return f"Opening bid is {opening_bid}. {bidder} bids:"
    
#Un seul tour
    def is_finished(self, someone_bid):
        return True

    def collect_bids(self, opening_bid, bidders):
        # Sans autre enchère le prix reste la mise à prix
        self.second_bid = opening_bid
        return super().collect_bids(opening_bid, bidders)

#Il faut suivre la deuxième enchère en plus
    def process_bid(self, bidder, bid):
        if bid > self.standing_bid:
            #L'ancienne meilleure enchère devient la deuxième
            self.second_bid = self.standing_bid
            self.standing_bid = bid
            self.winner = bidder
            return True
        if bid > self.second_bid:
            self.second_bid = bid
        return False
#Le prix c'est la deuxième enchère
    def final_price(self):
        return self.second_bid


if __name__ == "__main__":
    auction = VickreyAuction()
    auction.play()