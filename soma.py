from synapse import Synapse
from dendrite import Dendrite
from neuron import Neuron
from potentialcontroller import PotentialController

class Soma:
    synapses = []
    dendrites = []
    potential_controller = PotentialController()
    resting_potential = potential_controller.resting_potential()
    voltage_change = 0
    parent_neuron = Neuron()

    def __init__(self, parent_neuron):
        self.parent_neuron = parent_neuron

    def apply_voltage_change(self, voltage_change):
        self.voltage_change += voltage_change
        self.parent_neuron.axon.action_potential(self.resting_potential - self.voltage_change)