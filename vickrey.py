from utils import Cli
from auction import Auction

class VickreyAuction(Auction):
    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()
        super().__init__('Vickrey', cli=cli)

    def play(self):
        opening_bid,bidders=self.set_auction()

        standing_bid=opening_bid
        winners={}
        winner = None
        
        for bidder in bidders:
            bid = self.cli.prompt(
                                    f"Opening bid is {opening_bid}. {bidder} bids:"
                                )
            
            if bid is not None and bid!="":
                bid = int(bid)
                winners[bidder]=bid

        max_bid=max(winners.values())
        min_bin=min(winners.values())
        for bidder in winners:
            if winners[bidder]<max_bid and winners[bidder] > min_bin:
                winner=bidder
                standing_bid=winners[bidder]


        # Display winner
        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {winner}. Winning bid is {standing_bid}.")

if __name__ == "__main__":
    auction = VickreyAuction()
    auction.play()
