from soma import Soma
from axon import Axon

class Neuron:
    type = "pyramidal"
    soma = Soma 
    axon = Axon

    def __init__(self):
        self.soma = Soma(self)
        self.axon = Axon()
