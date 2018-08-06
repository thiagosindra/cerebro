from receptor import Receptor

class Synapse:
    receptors = [Receptor] * 1000
    neurotransmitters_in_cleft = 0
    presynaptic_neuron = None
    postsynaptic_soma = None
    postsynaptic_dendrite = None

    def __init__(self, presynaptic_neuron, postsynaptic_soma, postsynaptic_dendrite):
        """ connect this synapse from the presynaptic cell to the postsynaptic cell's soma """
        self.presynaptic_neuron = presynaptic_neuron
        self.postsynaptic_soma = postsynaptic_soma
        self.postsynaptic_dendrite = postsynaptic_dendrite
        for i in range(0, 999):
            self.receptors[i] = Receptor(postsynaptic_dendrite, postsynaptic_soma, 'ionotropic')
    
    def activate(self):
        """ activate the synapse by going through all receptors and trying to bind neurotransmitters in cleft """
        i = 0
        while self.neurotransmitters_in_cleft > 0 and i < len(self.receptors)-1:
            if self.receptors[i].bound_ligand_type is None:
                self.receptors[i].bound_ligand_type = 'neurotransmitter'
                self.neurotransmitters_in_cleft += 1
                receptor = self.receptors[i]
                receptor.activate_receptor(receptor)
            i += 1

    def remove_from_cleft(self):
        """ removes neurotransmitters from synaptic cleft
        depending on the type of neurotransmitter, run the
        neurotransmitter cleanup: reuptake, breakdown, etc.
        """
