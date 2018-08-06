from random import randint

from axonterminal import AxonTerminal

class Axon:
    axonTerminal = AxonTerminal()
    myelin = True
    diameter = 0.001 # in millimiter
    length = 100
    
    def __init__(self, myelin=None, diameter=None, length=None):
        if myelin is not None:
            self.myelin = myelin
        else:
            self.myelin = True if randint(1, 100) > 30 else False

        if diameter is not None:
            self.diameter = diameter
        else:
            self.diameter = randint(10, 100)/10000

        if length is not None:
            self.length = length
        else:
            self.length = randint(10, 1000)
