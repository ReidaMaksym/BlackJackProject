from card import Card
import json, random

def get_cards_from_file() -> list:
    """The function reads the file and returns its data"""

    data = []

    try:
        with open('./data/deck.json', 'r') as file:
            data = json.load(file)
    except FileNotFoundError:
        print("Error: the file 'deck.json' is not found")
    except json.JSONDecodeError:
        print("Error: Failed to decode JSON from the file. Check if the JSON is valid.")
    
    return data


class Deck:
    
    def __init__(self):
        self.cards = Deck.set_cards()


    @classmethod
    def set_cards(cls) -> list[Card]:
        """The method create the list of shuffeled Card objects and return it"""

        data = get_cards_from_file()
        cards = []

        for card in data:

            new_card = Card(card['suit'], card['rank'], card['value'])
            cards.append(new_card)
        

        return Deck.shuffle_cards(cards)
    

    @classmethod
    def shuffle_cards(cls, cards: list[Card]) -> list[Card]:
        """The method shuffles the cards in deck and returns it"""

        shuffled_deck = cards

        random.shuffle(shuffled_deck)

        return shuffled_deck


    def deal_card(self) -> dict:
        """The method retrieves the first card from the deck, returns it and removes it.
        If the deck is empty, returns None"""

        try:
            card = self.cards.pop(0)
        except IndexError:
            return {
                "success": False,
                "message": "The array is empty or invadi index is provided",
                "card": None
            }
        
        return {
            "success": True,
            "message": "The card is retrieved from the deck",
            "card": card
        }



