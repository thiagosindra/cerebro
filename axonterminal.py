import random

from neurotransmitter import Neurotransmitter
from synapse import Synapse
# from vesicle import Vesicle

class AxonTerminal:
    # vesicles = [Vesicle] * 1000 #[Neurotransmitter() for x in range(1,1000)]
    synapses = None
    axon = None
    total_vesicles = 1000
    vesicles_docked = 0
    max_vesicles_docked = 100
    vesicles_full = 0
    neuro_in_vesicle = 0 # current number of neurotransmitters inside each vesicle
    avg_neuro_vesicle = 1000 # average number of neurotransmitters stored in a vesicle
    avg_neuro_material = 1000000000 # avg amount of material available for synthesizing neurotransmitters
    neuro_material_available = 1000000000 # number of neurotransmitters that can be synthesized from the material available

    def __init__(self, axon):
        self.maintain()
        self.axon = axon
        return

    def maintain(self):
        self.synthesize_neurotransmitter()
        self.dock_vesicles()
        pass

    def form_synapse(self, soma, dendrite):
        self.synapse = Synapse(self, soma, dendrite)

    def dock_vesicles(self):
        vesicles_to_dock = self.max_vesicles_docked - self.vesicles_docked
        if vesicles_to_dock >= self.vesicles_full:
            self.vesicles_docked = self.vesicles_full
            self.vesicles_full = 0
        else:
            self.vesicles_docked += vesicles_to_dock
            self.vesicles_full -= vesicles_to_dock
        return
	
    def synthesize_neurotransmitter(self):
        while self.vesicles_full < self.total_vesicles - self.vesicles_docked and self.neuro_material_available > 0:
            if self.neuro_in_vesicle >= self.avg_neuro_vesicle:
                self.vesicles_full += 1
                self.neuro_material_available -= 1
                self.neuro_in_vesicle = 0
            else:
                self.neuro_in_vesicle += 1
        return

    def release_neurotransmitters(self):
        if self.vesicles_docked == 0:
            return
        self.synapse.neurotransmitters_in_cleft += self.vesicles_docked * self.avg_neuro_vesicle
        self.vesicles_docked = 0
        return

    def reuptake(self, neuro_material_available):
        self.neuro_material_available += neuro_material_available
        self.maintain()
