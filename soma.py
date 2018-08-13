#from synapse import Synapse
#from dendrite import Dendrite
#import Neuron
from threading import Timer

import potentialcontroller

class Soma:
    #synapses = []
    #dendrites = []
    voltage_change = 0
    parent_neuron = None

    def __init__(self, parent_neuron):
        self.parent_neuron = parent_neuron

    def apply_voltage_change(self, voltage_change):
        self.voltage_change += voltage_change
        self.parent_neuron.axon.action_potential(self.parent_neuron.id, potentialcontroller.PotentialController.resting_potential + self.voltage_change)
        self.dissipate_potential(voltage_change)

    def dissipate_potential(self, voltage_to_dissipate):
        dissipate_timer = Timer(voltage_to_dissipate/10, self.reduce_voltage_change, [voltage_to_dissipate, voltage_to_dissipate/100])
        dissipate_timer.start()
    
    def reduce_voltage_change(self, voltage_to_dissipate, interval):
        print("dissipated {} after {} seconds".format(voltage_to_dissipate, interval))
        self.voltage_change -= voltage_to_dissipate
        if self.voltage_change < 0:
            self.voltage_change = 0
