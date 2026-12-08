from auction import Auction


class VickreyAuction(Auction):
    auction_type = "Vickrey"

    def _price(self, highest_bid, second_highest_bid):
        return second_highest_bid


if __name__ == "__main__":
    VickreyAuction().play()
