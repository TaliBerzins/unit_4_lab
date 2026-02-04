num_cards: int = int(input("Enter number of cards to deal: "))
print("We will have this many cards", num_cards)
list_of_cards: list[str] = [("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K") * 4]
list_of_suits: list[str] = [("Hearts", "Diamonds", "Clubs", "Spades") *13]
print("List of cards:", list_of_cards)
print("List of suits:", list_of_suits)


for i in range(num_cards):
    print("Dealt card:", list_of_cards[i], "of", list_of_suits[i])

