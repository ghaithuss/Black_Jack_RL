from agent import Agent
import pickle
import random
from game import Game

agent=Agent()
with open ("brain.pkl","rb") as f:
    brain=pickle.load(f)
    agent.q=brain["Q"]
def play_round(agent):
    game=Game()
    player_total, player_ace = 0, False
    dealer_total, dealer_ace = 0, False
        
    dealer_card = game.get_card() 
    print(f"the dealer visible card is {dealer_card}") 
    dealer_total, dealer_ace = game.add_card(dealer_total, dealer_ace, dealer_card)
    dealer_total, dealer_ace = game.add_card(dealer_total, dealer_ace, game.get_card())   
        
    player_total, player_ace = game.add_card(player_total, player_ace, game.get_card())
    first_card=player_total
    print(f"your first card issssss {player_total}")
    player_total, player_ace = game.add_card(player_total, player_ace, game.get_card())
    print(f"your  second card is {player_total-first_card} so the total issssss {player_total}")

    state=(player_total,dealer_card,player_ace)
    while player_total <= 21:
            print(f"the state is {state} think deeply before you choose")
            choice = agent.choose_move(state,0)
            if choice == 1:
                print("so u choose to hit good job in ur case ill hit too🔥")
                player_total, player_ace = game.add_card(player_total, player_ace, game.get_card())
                print(f"your total right now is {player_total}")
                
            elif choice == 0:
                print("so u choose to stand , best choice if im in ur place ill do the same👌 ")
                break
            state=(player_total,dealer_card,player_ace)
            
    dealer_total = game.dealer_play(dealer_total, dealer_ace)
    print(f"the dealer total is {dealer_total}")
            
    reward = game.result(player_total, dealer_total)
    bust_d,bust_p=False,False
    if  dealer_total>21:
            bust_d=True
    if player_total>21:
            bust_p=True
    if reward == 1 and bust_d:
            print(f"ooo u win the dealer fall in the trap its a BUUST !!!!")
               
    elif reward == -1 and bust_p:
                            print(f"ooo u loose you fall in the trap its a BUUST !!!!")

    elif reward==1 :
                print(f"u win because the dealer total {dealer_total} is inferior than ur total {player_total}")
                
    elif reward==-1 :
                                print(f"u loose because the dealer total {dealer_total} is superior than ur total {player_total}")

    else:
                print(f"its a tie you {player_total} and the dealer {dealer_total} have the same score")
            



play_round(agent)