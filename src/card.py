
class Card:

    def __init__(self, suit: str, rank: str, value: int):
        self.suit = suit
        self.rank = rank
        self.value = value

    def __str__(self):
        
        return f"{self.suit}: {self.rank}; {self.value}"
    
    def __repr__(self):
        
        return f"<Card: suit = {self.suit}, rank = {self.rank}, value = {self.value}>"