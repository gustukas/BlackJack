from random import shuffle
from colored import Fore, Style
suits = ('Hearts', 'Diamonds', 'Spades', 'Clubs')
ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine',\
            'Ten', 'Jack', 'Queen', 'King', 'Ace')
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

dealer = Dealer()
player = Player("Jonas")
playersum = 0
dealersum = 0
bet_amount = ""

def hit_or_stand(deck,playersum):
    global dealersum
    choice = ""
    while choice not in ["stand","hit"]:
        choice = input("\nYour value Would you like to HIT or STAND? \n")
        choice.lower()
    while choice == "hit":
        playersum = 0
        dealersum = 0
        player.receive_one_card(deck.deal_one())
        for card in player.player_hand:
            print(f"{card} {card.value}")
            playersum = playersum + card.value
        if playersum > 21:
            for card in player.player_hand:
                if card.value == 11:
                    playersum = playersum - 10
                else: pass
        print(f"{Fore.blue}Your current sum is {playersum}{Style.reset}\n")
        print("\nThe dealer has:")
        for card in dealer.dealer_hand:
            print(card)
            dealersum = dealersum + card.value
        print(f"{Fore.blue}Dealer's current sum is {dealersum}{Style.reset}")
        if playersum > 21:
            print(f"You have {Fore.red}BUSTED!{Style.reset}")
            return
        choice = input("\nWould you like to HIT or STAND? \n")

    if choice == "stand":
        print("The dealer has:\n")
        while dealersum < 17:
            dealersum = 0
            dealer.receive_one_card(deck.deal_one())
            for card in dealer.dealer_hand:
                dealersum = dealersum + card.value
        for card in dealer.dealer_hand:
            print(f"{card} {card.value}")




        print(f"{Fore.blue}Dealer's current sum is {dealersum}{Style.reset}")
        print(f"{Fore.blue}Your current sum is {playersum}{Style.reset}\n")


        if dealersum > 21:
            for card in dealer.dealer_hand:
                if card.value == 11:
                    dealersum = dealersum - 10
                elif dealersum > 21:
                    player.balance = player.balance + 2*(bet_amount)
                    print(f"{Fore.green}The dealer has BUSTED! You have won.{Style.reset}")
                return
        elif dealersum > playersum:
            print(f"{Fore.red}Dealer has won!{Style.reset}")
        elif dealersum < playersum:
            player.balance = player.balance + 2*(bet_amount)
            print(f"{Fore.green}You have won!{Style.reset}")
        elif dealersum == playersum:
            player.balance = player.balance + bet_amount
            print("PUSH!")

def print_chips(balance):
    print(f"Your current chip balance: {Fore.green}{balance}{Style.reset} Chips\n")


def place_bet():
    global bet_amount
    bet_amount = 0
    print(f"Your current chip balance: {Fore.green}{player.balance}{Style.reset} Chips\n")
    while bet_amount not in range(1,player.balance+1):
        bet_amount = input("Please place your bet: ")
        try:
            bet_amount = int(bet_amount)
            if bet_amount > player.balance:
                print(f"Sorry, you do not have enough chips, your current balance is:\
                       {Fore.green}{player.balance}{Style.reset} Chips.")
        except:
            pass
    player.balance = player.balance - bet_amount

def ask_to_continue():
    choice = ""
    while choice not in ["Y","N"]:
        choice = input("Would you like to continue with another game? Y or N: ")
        choice = choice.upper()
    if choice == "Y":
        logic()
    if choice == "N":
        return

def bankrupcy_detector(balance):
    if balance == 0:
        print(f"{Fore.red}You have ran out of money!{Style.reset}")
        return



def logic():
    thedeck = Deck()
    thedeck.shuffle()
    player.player_hand = []
    dealer.dealer_hand = []
    dealersum = 0
    playersum = 0
    place_bet()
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
        print(f"The dealer currently has:\n{card} {card.value}")
    print(f"{Fore.blue}Dealer's current sum is {dealersum}{Style.reset}")
    hit_or_stand(thedeck,playersum)
    print_chips(player.balance)
    bankrupcy_detector(player.balance)
    ask_to_continue()



logic()
