import numpy as np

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

def pacifist(x: list[int]) -> list[int]:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    for i in range(len(x)):
        actions.append(0)    
    return actions 


#The warmonger

def warmonger(x: list[int]) -> list[int]:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    for i in range(len(x)):
        actions.append(1)
    return actions


#The copycat

def copycat(x: list[int]) -> list[int]:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    for i in range(len(x)):
        if i == 0:
            actions.append(0)
        else:
            actions.append(x[i-1])
    return actions    


#Two strikes

def twostrikes(x: list[int]) -> list[int]:
    """Docstring"""
    actions = []
    hits = 0 
    olivebranches = 0
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    for i in range(len(x)):
        if hits >= 2:
            actions.append(1)
        else:
            actions.append(0)
        if x[i] == 1:
            hits += 1
        else:
            olivebranches += 1
    return actions 


#The forgiver

def forgiver(x: list[int]) -> list[int]:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    for i in range(len(x)):
        if i < 2:
            actions.append(0)
        else:
            if x[i-1] + x[i-2] == 2:
                actions.append(1)
            else:
                actions.append(0)
    return actions 


#The raidor

def raidor(x: list[int]) -> list[int]:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    for i in range(len(x)):
        if (i+1) % 5 == 0:
            actions.append(1)
        else:
            actions.append(0)
    return actions 


#The optimizer

def optimizer(x: list[int]) -> list[int]:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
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
    return actions 


#The endgamer

def endgamer(x: list[int]) -> list[int]:
    """Docstring"""
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    for i in range(len(x)):
        if i == 0:
            actions.append(0)
            continue
        if (i+1) < 96:
            actions.append(x[i-1])
        else:
            actions.append(1)
    return actions 

#print("H:", history)
#print("P:", pacifist(history))
#print("W:", warmonger(history))
#print("C:", copycat(history))
#print("T:", twostrikes(history))
#print("F:", forgiver(history))
#print("R:", raidor(history))
#print("O:", optimizer(history))
#print("E:", endgamer(history))


def one_v_one(x,y):
    p1_pros_gain = 0
    p2_pros_gain = 0
    for in in range(len(x)):
        if x[i] == 0 and y[i] == 0:
            p1_pros_gain += 3
            p2_pros_gain += 3
        if x[i] == 0 and y[i] == 1:
            p2_pros_gain += 5
        if x[i] == 1 and y[i] == 0:
            p1_pros_gain += 5
        if x[i] == 1 and y[i] == 1:
            p1_pros_gain += 1
            p2_pros_gain += 1
    p1_mean_pros = p1_pros_gain/len(x)
    p2_mean_pros = p2_pros_gain/len(x)
    return p1_mean_pros, p2_mean_pros





#strategies = [pacifist, warmonger, copycat, twotrikes, forgiver, raidor, optimizer, endgamer]

