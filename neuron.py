import random
import string

import soma
import axon

class Neuron:
    id = None
    type = "pyramidal"
    soma# = soma.Soma 
    axon# = axon.Axon

    def __init__(self):
        self.id = random.randint(1,100000) #''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        self.soma = soma.Soma(self)
        self.axon = axon.Axon(self)

    def develop_connection(self):
        self.axon.grow()

    def fire(self):
        self.axon.action_potential(self.id)
