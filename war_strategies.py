import numpy as np
import matplotlib.pyplot

#attack = 1
#olivebranch = 0

def random_history_generator(x: int) -> list[int]:
    """Docstring"""
    history = []
    if not isinstance(x, int):
        raise TypeError("x must be an integer")
    if not x > 0:
        raise ValueError("x must be a positive integer")
    for i in range(x):
        history.append(np.random.randint(0,2))
    return history

nevents = 100

history = random_history_generator(nevents)


#The pacifist

def pacifist(x: list[int]) -> int:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0

    for i in range(len(x)):
        actions.append(0)    
    return actions[-1]


#The warmonger

def warmonger(x: list[int]) -> int:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 1
    for i in range(len(x)):
        actions.append(1)
    return actions[-1]


#The copycat

def copycat(x: list[int]) -> int:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0
    for i in range(len(x)):
        if i == 0:
            actions.append(0)
        else:
            actions.append(x[i-1])
    return actions[-1]    


#Two strikes

def twostrikes(x: list[int]) -> int:
    """Docstring"""
    actions = []
    hits = 0 
    olivebranches = 0
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0
    for i in range(len(x)):
        if hits >= 2:
            actions.append(1)
        else:
            actions.append(0)
        if x[i] == 1:
            hits += 1
        else:
            olivebranches += 1
    return actions[-1] 


#The forgiver

def forgiver(x: list[int]) -> int:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0
    for i in range(len(x)):
        if i < 2:
            actions.append(0)
        else:
            if x[i-1] + x[i-2] == 2:
                actions.append(1)
            else:
                actions.append(0)
    return actions[-1] 


#The raidor

def raidor(x: list[int]) -> int:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0
    for i in range(len(x)):
        if (i+1) % 5 == 0:
            actions.append(1)
        else:
            actions.append(0)
    return actions[-1] 


#The optimizer

def optimizer(x: list[int]) -> int:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0
    for i in range(len(x)):
        if i == 0:
                actions.append(0)
                continue
        prosperity_gain = 0
        if actions[i-1] == 0 and x[i-1] == 0:
            prosperity_gain = 3
        if actions[i-1] == 0 and x[i-1] == 1:
            prosperity_gain = 0
        if actions[i-1] == 1 and x[i-1] == 1:
            prosperity_gain = 1
        if actions[i-1] == 1 and x[i-1] == 0:
            prosperity_gain = 5

        if prosperity_gain > 1:
            actions.append(actions[i-1])
        else:
            actions.append(1 - actions[i-1])
    return actions[-1] 


#The endgamer

def endgamer(x: list[int]) -> int:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0
    for i in range(len(x)):
        if i == 0:
            actions.append(0)
            continue
        if (i+1) < 96:
            actions.append(x[i-1])
        else:
            actions.append(1)
    return actions[-1] 

#print("H:", history)
#print("P:", pacifist(history))
#print("W:", warmonger(history))
#print("C:", copycat(history))
#print("T:", twostrikes(history))
#print("F:", forgiver(history))
#print("R:", raidor(history))
#print("O:", optimizer(history))
#print("E:", endgamer(history))

nrounds = 100

def one_v_one(x,y,z):
    """docstring"""
    if not isinstance(z, int):
        raise TypeError("z must be an integer.")
    if z <= 0:
        raise ValueError("z must be positive.")
    p1_pros_gain = 0
    p2_pros_gain = 0
    p1_history = []
    p2_history = []
    for i in range(z):
        p1_action = x(p2_history)
        p2_action = y(p1_history)
        p1_history.append(p1_action)
        p2_history.append(p2_action)
        if p1_action == 0 and p2_action == 0:
            p1_pros_gain += 3
            p2_pros_gain += 3
        if p1_action == 0 and p2_action == 1:
            p2_pros_gain += 5
        if p1_action == 1 and p2_action == 0:
            p1_pros_gain += 5
        if p1_action == 1 and p2_action == 1:
            p1_pros_gain += 1
            p2_pros_gain += 1
    p1_mean_pros = p1_pros_gain/z
    p2_mean_pros = p2_pros_gain/z
    return p1_mean_pros, p2_mean_pros

print(one_v_one(pacifist, warmonger, nrounds))


#Tournament:

competitors = [pacifist, warmonger, copycat, twostrikes, forgiver, raidor, optimizer, endgamer]

mean_pros = np.zeros(len(competitors))

for i in range(len(competitors)):
    for j in range(len(competitors)):
        mean_pros[i] += one_v_one(competitors[i], competitors[j], nrounds)[0]

mean_pros = mean_pros/len(competitors)

ranking = np.argsort(mean_pros)[::-1]

for i in ranking:
    print(competitors[i].__name__, mean_pros[i])




         
