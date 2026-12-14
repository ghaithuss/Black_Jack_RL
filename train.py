import pickle
from agent import Agent,training_game,learn
agent=Agent()
eps=1
for i in range(500000):
    hyst,reward=training_game(agent,eps)
    learn(agent,hyst,reward,alpha=0.01)
    eps=eps*0.99999
brain={"Q":agent.q}
with open("brain.pkl","wb") as f:
    pickle.dump(brain,f)