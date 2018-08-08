from random import randint

from axonterminal import AxonTerminal
from potentialcontroller import PotentialController

class Axon:
    axon_terminal = AxonTerminal()
    resting_potential = PotentialController().resting_potential()
    axon_hillock_potential = resting_potential
    threshold_potential = -40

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

    def action_potential(self, psp):
        if psp < self.threshold_potential:
            print("ACTION POTENTIAL TRIGGERED")