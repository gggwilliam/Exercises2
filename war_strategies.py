import numpy as np

attack = 1
olivebranch = 0

#history = []

nevents = 10

def random_history_generator(x: int) -> list[int]:
    """Docstring"""
    history = []
    for i in range(x):
        history.append(np.random.randint(0,2))
    return history



print(random_history_generator(5))


#The pacifist

def pacifist(x: list[int]) -> str:
    hits = 0
    olivebranches = 0
    for i in range(len(x)):
        if x[i] == 1:
            hits += 1
        else
            olivebranches += 1
    return 'Olivebranch' 