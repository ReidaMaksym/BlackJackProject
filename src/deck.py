# from src.card import Card
import json

def get_cards_from_file() -> list:
    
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
    def set_cards(cls):
        data = get_cards_from_file()

        print(data)


deck = Deck()

print(deck.cards)


