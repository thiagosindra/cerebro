import soma
import axon

class Neuron:
    type = "pyramidal"
    soma# = soma.Soma 
    axon# = axon.Axon

    def __init__(self):
        self.soma = soma.Soma(self)
        self.axon = axon.Axon()

    def develop_connection(self):
        self.axon.grow()

    def fire(self):
        self.axon.action_potential()
