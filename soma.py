#from synapse import Synapse
#from dendrite import Dendrite
#import Neuron
from potentialcontroller import PotentialController

class Soma:
    #synapses = []
    #dendrites = []
    voltage_change = 0
    parent_neuron = None

    def __init__(self, parent_neuron):
        self.parent_neuron = parent_neuron

    def apply_voltage_change(self, voltage_change):
        self.voltage_change += voltage_change
        self.parent_neuron.axon.action_potential(self.parent_neuron.id, PotentialController.resting_potential + self.voltage_change)
