import numpy as np

#attack = 1
#olivebranch = 0

def random_history_generator(x: int) -> list[int]:
    """Docstring"""
    history = []
    for i in range(x):
        history.append(np.random.randint(0,2))
    return history

nevents = 10

history = random_history_generator(nevents)

print("History:", history)

#The pacifist

def pacifist(x: list[int]) -> list[int]:
    """Docstring"""
    actions = []
    for i in range(len(x)):
        actions.append(0)    
    return actions 

print("Pacifist:", pacifist(history))

#The warmonger

def warmonger(x: list[int]) -> list[int]:
    "Docstring"
    actions = []
    for i in range(len(x)):
        actions.append(1)
    return actions

print("Warmonger:", warmonger(history))
