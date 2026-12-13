import random


class Game:
    def __init__(self):
        self.cards = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

    def get_card(self):
        return random.choice(self.cards)

    def add_card(self, total, usable_ace, card):
        if card == 1 and total + 11 <= 21:
            total = total + 11
            usable_ace = True
        else:
            total = total + card

        if total > 21 and usable_ace == True:
            total = total - 10
            usable_ace = False

        return total, usable_ace

    def dealer_play(self, total, usable_ace):
      
        while total < 17:
            total, usable_ace = self.add_card(total, usable_ace, self.get_card())
        return total

    def result(self, player_total, dealer_total):
        
        if player_total > 21:
            return -1
        if dealer_total > 21:
            return 1
        if player_total > dealer_total:
            return 1
        if player_total < dealer_total:
            return -1
        return 0


if __name__ == "__main__":
    game = Game()

    player_total, player_ace = 0, False
    dealer_total, dealer_ace = 0, False

    dealer_card = game.get_card()  
    dealer_total, dealer_ace = game.add_card(dealer_total, dealer_ace, dealer_card)
    dealer_total, dealer_ace = game.add_card(dealer_total, dealer_ace, game.get_card())   

    player_total, player_ace = game.add_card(player_total, player_ace, game.get_card())
    player_total, player_ace = game.add_card(player_total, player_ace, game.get_card())

    print("dealer shows:", dealer_card)
    print("your total:", player_total)

    
    while player_total <= 21:
        choice = input("1 = hit, 0 = stand: ")
        if choice == "1":
            player_total, player_ace = game.add_card(player_total, player_ace, game.get_card())
            print("your total:", player_total)
        elif choice == "0":
            break
        else:
            print("type 1 or 0 bratuha!")

    if player_total > 21:
        print("BUUUST!!")
    else:
        print("dealer's hand:", dealer_total)
        dealer_total = game.dealer_play(dealer_total, dealer_ace)
        print("dealer ends at:", dealer_total)

    reward = game.result(player_total, dealer_total)
    if reward == 1:
        print("u win")
    elif reward == -1:
        print("u loose")
    else:
        print("tie")