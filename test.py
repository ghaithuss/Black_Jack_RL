import pickle

with open("brain.pkl","rb") as f:
    brain=pickle.load(f)

q=brain["Q"]
state=(17,6,False)
q_hit   = q.get((state,1), 0.0)
q_stand = q.get((state,0), 0.0)

print("hit:", q_hit, "   stand:", q_stand)