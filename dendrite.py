from synapse import Synapse
from neuron import Neuron

class Dendrite:
    neuron = None
    synapses = []

    def __init__(self, neuron):
        self.neuron = neuron
