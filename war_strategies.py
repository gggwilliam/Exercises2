import numpy as np
import matplotlib.pyplot

#Pseudocode for the strategies:
#I want to implement the stragegies as functions that take lists of historic actions. I want to make a function that makes a list of random events of 1s and 0s
#as proxies for war and peace. I want to use for loops and if statements to filter the lists and make the appropriate output for the function. 
#I want to make a function that takes two strategies and make them compete. i want to save their presperity gains aand calculate the mean and store the values
#so i can afterwards decide which strategy maximixed presperity. I want to make a strateg myself using for loops and if statements, that reacts to 
#the opponents previous actions. I want to make several tournaments using for loops, having every strategy compete against each other. I want to make smaller 
#tournaments in relevant subsets of strategies to detect which ones are the best. i want to make a final tournament with all strategies including my own, 
#and i want to try to discuss my results. 


#attack = 1
#olivebranch = 0

def random_history_generator(x: int) -> list[int]:
    """Docstring
    Description: This function generates a random history of actions (0s and 1s) of length x.
    
    Args:
        x (int): The length of the history to be generated. Must be a positive integer
        
    Returns:
        list[int]: A list of length x containing random 0s and 1s.
        
    Raises:
        TypeError: If x is not an integer.
        ValueError: If x is not a positive integer.
        
    Example:
        >>> random_history_generator(5)
        [0, 1, 0, 1, 1]
        """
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
    """Docstring
    Description: This function implements the pacifist strategy, which always chooses peace (0) regardless of the opponent's previous actions.
    
    Args:
        x (list[int]): A list of the opponent's previous actions. Must be a list of integers (0s and 1s).
        
    Returns:
        int: Always returns 0, indicating peace.
        
    Raises:
        TypeError: If x is not a list.
        
    Example:
        >>> pacifist([0, 1, 0])
        0
    """
    if not isinstance(x, list):
        raise TypeError("x must be a list.")    
    return 0


#The warmonger

def warmonger(x: list[int]) -> int:
    """Docstring
    Description: This function implements the warmonger strategy, which always chooses to attack (1) regardless of the opponent's previous actions.
    
    Args:
        x (list[int]): A list of the opponent's previous actions. Must be a list of integers (0s and 1s).
        
    Returns:
        int: Always returns 1, indicating an attack.
        
    Raises:
        TypeError: If x is not a list.
        
    Example:
        >>> warmonger([0, 1, 0])
        1
    """
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    return 1


#The copycat

def copycat(x: list[int]) -> int:
    """Docstring
    Description: This function implements the copycat strategy, which mimics the opponent's previous action.
    
    Args:
        x (list[int]): A list of the opponent's previous actions. Must be a list of integers (0s and 1s).
        
    Returns:
        int: Returns the same action as the opponent's previous action.
        
    Raises:
        TypeError: If x is not a list.
        
    Example:
        >>> copycat([0, 1, 0])
        0
    """
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0
    else:
        return x[-1]   


#Two strikes

def twostrikes(x: list[int]) -> int:
    """Docstring
    Description: This function implements the two strikes strategy, which attacks after the opponent has attacked twice.
    
    Args:
        x (list[int]): A list of the opponent's previous actions. Must be a list of integers (0s and 1s).
        
    Returns:
        int: Returns 1 if the opponent has attacked twice, otherwise returns 0.
        
    Raises:
        TypeError: If x is not a list.
        
    Example:
        >>> twostrikes([0, 1, 1])
        1
    """
    actions = []
    hits = 0 
    olivebranches = 0
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0
    for i in range(len(x)):
        if x[i] == 1:
            hits += 1
        else:
            olivebranches += 1
        if hits >= 2:
            actions.append(1)
        else:
            actions.append(0)
    return actions[-1] 


#The forgiver

def forgiver(x: list[int]) -> int:
    """Docstring
    Description: This function implements the forgiver strategy, which forgives the opponent's previous action. Only attacks if the opponent has attacked twice in a row.
    
    Args:
        x (list[int]): A list of the opponent's previous actions. Must be a list of integers (0s and 1s).
        
    Returns:
        int: Returns 1 if the opponent has attacked twice in a row, otherwise returns 0.
        
    Raises:
        TypeError: If x is not a list.
        
    Example:
        >>> forgiver([0, 1, 1])
        1
    """
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    if len(x) == 0:
        return 0
    for i in range(len(x)):
        if i < 1:
            actions.append(0)
        else:
            if x[i] + x[i-1] == 2:
                actions.append(1)
            else:
                actions.append(0)
    return actions[-1] 


#The raidor

def raidor(x: list[int]) -> int:
    """Docstring
    Description: This function implements the raidor strategy, which attacks every 5th round regardless of the opponent's previous actions.
    
    Args:
        x (list[int]): A list of the opponent's previous actions. Must be a list of integers (0s and 1s).
        
    Returns:
        int: Returns 1 if the current round is the 5th round, otherwise returns 0.
        
    Raises:
        TypeError: If x is not a list.
        
    Example:
        >>> raidor([0, 1, 0, 1, 0])
        1
    """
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
    """Docstring
    Description: This function implements the optimizer strategy, which chooses the action that maximizes prosperity, based on the opponent's previous actions.
    
    Args:
        x (list[int]): A list of the opponent's previous actions. Must be a list of integers (0s and 1s).
        
    Returns:
        int: Returns the action that maximizes prosperity.
        
    Raises:
        TypeError: If x is not a list.
        
    Example:
        >>> optimizer([0, 1, 0])
        1
    """
    actions = []
    if not isinstance(x, list):
        raise TypeError("x must be a list.")
    actions.append(0)

    for i in range(len(x)):
        prosperity_gain = 0

        if actions[i] == 0 and x[i] == 0:
            prosperity_gain = 3
        elif actions[i] == 0 and x[i] == 1:
            prosperity_gain = 0
        elif actions[i] == 1 and x[i] == 1:
            prosperity_gain = 1
        elif actions[i] == 1 and x[i] == 0:
            prosperity_gain = 5

        if prosperity_gain > 1:
            actions.append(actions[i])
        else:
            actions.append(1 - actions[i])

    return actions[-1] 


#The endgamer

def endgamer(x: list[int]) -> int:
    """Docstring
    Description: This function implements the endgamer strategy, which copycats the first 95 times but then attacks in the last 5 rounds of the game, regardless of the opponent's previous actions.
    
    Args:
        x (list[int]): A list of the opponent's previous actions. Must be a list of integers (0s and 1s).
        
    Returns:
        int: Returns 1 if the current round is in the last 5 rounds, otherwise returns 0.
        
    Raises:
        TypeError: If x is not a list.
        
    Example:
        >>> endgamer([0, 1, 0, 1, 0])
        0
    """
    if not isinstance(x, list):
        raise TypeError("x must be a list.")

    if len(x) < 95:
        if len(x) == 0:
            return 0
        return x[-1]
    else:
        return 1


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

def one_v_one(x: callable, y: callable, z: int) -> tuple[float, float]:
    """Docstring
    Description: This function simulates a one-on-one game between two strategies, x and y, for z rounds. It calculates the mean prosperity gained by each strategy over the rounds.
    
    Args:
        x (function): The first strategy function.
        y (function): The second strategy function.
        z (int): The number of rounds to simulate. Must be a positive integer.
        
    Returns:
        tuple[float, float]: A tuple containing the mean prosperity gained by strategy x and strategy y over z rounds
        
    Raises:
        TypeError: If z is not an integer.
        ValueError: If z is not a positive integer.
        
    Example:
        >>> one_v_one(pacifist, warmonger, 10)
        (0.0, 5.0)"""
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

#print(one_v_one(pacifist, warmonger, nrounds))


#Tournament 1:

competitors = [pacifist, warmonger, copycat, twostrikes, forgiver, raidor, optimizer, endgamer]

mean_pros = np.zeros(len(competitors))

for i in range(len(competitors)):
    for j in range(len(competitors)):
        mean_pros[i] += one_v_one(competitors[i], competitors[j], nrounds)[0]

mean_pros = mean_pros/len(competitors)

ranking = np.argsort(mean_pros)[::-1]

print("Grand tournament ranking:")

for i in ranking:
    print(competitors[i].__name__, mean_pros[i])

#I observe that the top three strategies are twostrikes, endgamer and copycat. The worst ones are
#raidor, warmonger and pacifist. I observe that the best strategies are those, that have a response
#based on what the opponent did, whereas the worst strategies are those, that do not choose an
#action based on what the opponent did, but just has a set pattern of peace/war.

#I try a tournament with only the strategies that adapt based on the opponents move:

#Tournament 2:

adaptive_strategies = [copycat, twostrikes, forgiver, optimizer, endgamer]

mean_pros = np.zeros(len(adaptive_strategies))

for i in range(len(adaptive_strategies)):
    for j in range(len(adaptive_strategies)):
        mean_pros[i] += one_v_one(adaptive_strategies[i], adaptive_strategies[j], nrounds)[0]

mean_pros = mean_pros/len(adaptive_strategies)

ranking = np.argsort(mean_pros)[::-1]

print("Adaptive tournament ranking:")

for i in ranking:
    print(adaptive_strategies[i].__name__, mean_pros[i])

#Now i observe that copycat is the best strategy, 
#followed by twostrikes and forgiver and then optimizr and endgamer.

#I investigate a tournament with only the static strategies:

#Tournament 3:

static_strategies = [pacifist, warmonger, raidor]

mean_pros = np.zeros(len(static_strategies))

for i in range(len(static_strategies)):
    for j in range(len(static_strategies)):
        mean_pros[i] += one_v_one(static_strategies[i], static_strategies[j], nrounds)[0]

mean_pros = mean_pros/len(static_strategies)

ranking = np.argsort(mean_pros)[::-1]

print("Static tournament ranking:")

for i in ranking:
    print(static_strategies[i].__name__, mean_pros[i])
         
#Here i observe that warmonger is the best strategy by far, and pacifist is the worst one.

#trying to make my own strategy, that attacks twice when attacked once:



def retribution(x: list[int]) -> int:
    """Docstring
        Description: This function implements the retribution strategy, which attacks twice when attacked once by the opponent. 2 counterattacks are given for every attack by the opponent.
        
        Args:
            x (list[int]): A list of the opponent's previous actions. Must be a list of integers (0s and 1s).
            
        Returns:
            int: Returns 1 if the opponent has attacked, otherwise returns 0.
            
        Raises:
            TypeError: If x is not a list.
            
        Example:
            >>> retribution([0, 1, 0])
            1
        """
    if not isinstance(x, list):
        raise TypeError("x must be a list.")

    retaliations = 0

    for i in range(len(x)):
        if retaliations > 0:
            retaliations -= 1

        if x[i] == 1:
            retaliations += 2

    if retaliations > 0:
        return 1
    else:
        return 0


#Testing my strategy in a final tournament

grand_competitors = [retribution, pacifist, warmonger, copycat, twostrikes, forgiver, raidor, optimizer, endgamer]

mean_pros = np.zeros(len(grand_competitors))

for i in range(len(grand_competitors)):
    for j in range(len(grand_competitors)):
        mean_pros[i] += one_v_one(grand_competitors[i], grand_competitors[j], nrounds)[0]

mean_pros = mean_pros/len(grand_competitors)

ranking = np.argsort(mean_pros)[::-1]

print("Final tournament ranking:")

for i in ranking:
    print(grand_competitors[i].__name__, mean_pros[i])

#I observe that my strategy gets a silver medal.
