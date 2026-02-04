import random
num_cards: int = int(input("Enter number of cards to deal: "))
print("We will have this many cards", num_cards)
list_of_cards: list[str] = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"] * 4
list_of_suits: list[str] = ["Hearts", "Diamonds", "Clubs", "Spades"] * 13
print(list_of_cards)
random_index: int = random.randint(0, len(list_of_cards) - 1)
print(random_index)
print(len(list_of_cards))


for i in range(num_cards):
    random_index = random.randint(0, len(list_of_cards) - 1)
    print("Dealt card:", list_of_cards[random_index], "of", list_of_suits[random_index])
    list_of_cards.pop(random_index)
    list_of_suits.pop(random_index)


