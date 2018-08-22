from random import randint

from axonterminal import AxonTerminal
from potentialcontroller import PotentialController
import extracellularspace
import neuron
import logger

class Axon:
    axon_terminals = [AxonTerminal]
    resting_potential = PotentialController.resting_potential
    axon_hillock_potential = resting_potential
    threshold_potential = -40
    parent_neuron = None

    myelin = True
    diameter = 0.001 # in millimiter
    length = 100
    
    def __init__(self, parent_neuron, myelin=None, diameter=None, length=None):
        #self.axon_terminal = AxonTerminal(self)
        self.axon_terminals = []
        self.parent_neuron = parent_neuron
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

    def action_potential(self, neuron_id, psp=None):
        if psp is not None:
            logger.log("Trying to trigger AP on {} with psp {}".format(neuron_id, psp))
        if psp is None or psp >= self.threshold_potential:
            if psp is not None:
                print("\nACTION POTENTIAL TRIGGERED by neuron {} from layer {}\n".format(self.parent_neuron.id, self.parent_neuron.layer))
            for axon_terminal in self.axon_terminals:
                if axon_terminal.synapse is not None:
                    axon_terminal.synapse.activate()

    def form_synapse(self, soma, dendrite):
        axon_terminal = AxonTerminal(self)
        self.axon_terminals.append(axon_terminal)
        axon_terminal.form_synapse(soma, None)

    def grow(self):
        postsynaptic_neuron = extracellularspace.ExtraCellularSpace().available_neuron()
        self.form_synapse(postsynaptic_neuron.soma, None)
