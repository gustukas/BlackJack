from colored import Fore, Back, Style
from random import shuffle
suits = ('Hearts', 'Diamonds', 'Spades', 'Clubs')
ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
values = {'Two':2, 'Three':3, 'Four':4, 'Five':5, 'Six':6, 'Seven':7, 'Eight':8,
            'Nine':9, 'Ten':10, 'Jack':10, 'Queen':10, 'King':10, 'Ace':11}
class Card:

    def __init__(self,suit,rank):
        self.rank = rank
        self.suit = suit
        self.value = values[self.rank]

    def __str__(self):
        return self.rank + " of " + self.suit



class Deck:

    def __init__(self):

        self.all_cards = []

        for suit in suits:
            for rank in ranks:
                created_card = Card(suit,rank)
                self.all_cards.append(created_card)

    def shuffle(self):
        shuffle(self.all_cards)

    def __str__(self):
        for i in self.all_cards:
            print(i)

    def deal_one(self):
        return self.all_cards.pop(-1)


class Dealer:

    def __init__(self):
        self.dealer_hand = []

    def receive_one_card(self,newcard):
        self.dealer_hand.append(newcard)


class Player:

    def __init__(self,name,balance=500):
        self.balance = balance
        self.name = name
        self.player_hand = []

    def receive_one_card(self,newcard):
        self.player_hand.append(newcard)

thedeck = Deck()
thedeck.shuffle()
dealer = Dealer()
player = Player("Jonas")
playersum = 0
dealersum = 0
playerbust = False
dealerbust = False
bet_amount = ""




def hit_or_stand():
    global playersum, dealersum, playerbust, dealer_bust
    choice = ""
    while choice not in ["stand","hit"]:
        choice = input("\nYour value Would you like to HIT or STAND? \n")
        choice.lower()
    while choice == "hit":
        playersum = 0
        dealersum = 0
        player.receive_one_card(thedeck.deal_one())
        for card in player.player_hand:
            print(f"{card} {card.value}")
            playersum = playersum + card.value
        print(f"{Fore.blue}Your current sum is {playersum}{Style.reset}\n")
        print("\nThe dealer has:")
        for card in dealer.dealer_hand:
            print(card)
            dealersum = dealersum + card.value
        print(f"{Fore.blue}Dealer's current sum is {dealersum}{Style.reset}")
        if playersum > 21:
            print("You have BUSTED!")
            return
        choice = input("\nYour value Would you like to HIT or STAND? \n")




    if choice == "stand":
        print("The dealer has:\n")
        while dealersum < 17:
            dealersum = 0
            dealer.receive_one_card(thedeck.deal_one())
            for card in dealer.dealer_hand:
                dealersum = dealersum + card.value

        for card in dealer.dealer_hand:
            print(f"{card} {card.value}")

        print(f"{Fore.blue}Dealer's current sum is {dealersum}{Style.reset}")
        print(f"{Fore.blue}Your current sum is {playersum}{Style.reset}\n")


        if dealersum > 21:
            player.balance = player.balance + 2*(bet_amount)
            print(f"{Fore.green}The dealer has BUSTED! You have won.{Style.reset}")
            return
        elif dealersum > playersum:
            print(f"{Fore.red}Dealer has won!{Style.reset}")
        elif dealersum < playersum:
            player.balance = player.balance + 2*(bet_amount)
            print(f"{Fore.green}You have won!{Style.reset}")
        elif dealersum == playersum:
            player.balance = player.balance + 2*(bet_amount)
            print("PUSH!")

def place_bet():
    global bet_amount
    while bet_amount not in range(0,player.balance+1):
        bet_amount = input("Please place your bet: ")
        try:
            bet_amount = int(bet_amount)
        except: pass
    player.balance = player.balance - bet_amount







def logic():
    place_bet()
    global playersum, dealersum
    player.receive_one_card(thedeck.deal_one())
    player.receive_one_card(thedeck.deal_one())
    print("\nYou currently have:")
    for card in player.player_hand:
        playersum = card.value + playersum
        print(f"{card} {card.value}")
    print(f"{Fore.blue}Your current sum is {playersum}{Style.reset}\n")

    dealer.receive_one_card(thedeck.deal_one())
    for card in dealer.dealer_hand:
        dealersum = dealersum + card.value
        print(f"The dealer has:\n{card} {card.value}")
    print(f"{Fore.blue}Dealer's current sum is {dealersum}{Style.reset}")
    hit_or_stand()
    print(player.balance)


logic()
