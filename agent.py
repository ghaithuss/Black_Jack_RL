import random
from game import Game

class Agent:

    def __init__(self):
        self.totals={}
        self.counts={}

    def get_q(self,state,move):
        try:
            return self.totals[(state,move)]/self.counts[(state,move)]
        except KeyError:
            return 0.0
    def choose_move(self,state,eps):
      
        moves=[0,1]
        if random.random()<eps:
            return random.choice(moves)
        q_hit=self.get_q(state,1)
        q_stand=self.get_q(state,0)
        if q_hit>q_stand:
            return 1
        else:
            return 0

def training_game(agent,eps):
    game=Game()
    list_p=[]
    player_total, player_ace = 0, False
    dealer_total, dealer_ace = 0, False
    
    dealer_card = game.get_card()  
    dealer_total, dealer_ace = game.add_card(dealer_total, dealer_ace, dealer_card)
    dealer_total, dealer_ace = game.add_card(dealer_total, dealer_ace, game.get_card())   
    
    player_total, player_ace = game.add_card(player_total, player_ace, game.get_card())
    player_total, player_ace = game.add_card(player_total, player_ace, game.get_card())
    state=(player_total,dealer_card,player_ace)
    while player_total <= 21:
        choice = agent.choose_move(state,eps)
        list_p.append((state,choice))
        if choice == 1:
            player_total, player_ace = game.add_card(player_total, player_ace, game.get_card())
            
        elif choice == 0:
            break
        state=(player_total,dealer_card,player_ace)
        
    dealer_total = game.dealer_play(dealer_total, dealer_ace)
        
    reward = game.result(player_total, dealer_total)
    if reward == 1:
            print("u win")
    elif reward == -1:
            print("u loose")
    else:
            print("tie")
    return list_p,reward

def learn(agent,list_p,reward):
    for pair in list_p:
        agent.totals[pair] = agent.totals.get(pair, 0) + reward
        agent.counts[pair] = agent.counts.get(pair, 0) + 1

