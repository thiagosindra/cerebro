from dendrite import Dendrite
from soma import Soma

class Receptor:
    dendrite = None
    soma = None
    receptor_type = 'ionotropic' # ionotropic, metabotropic
    neurotransmitter_type = None # ACh, Glutamate, GABA, etc
    bound_ligand_type = None # neurotransmitter, agonist, antagonist
    
    def __init__(self, dendrite, soma, receptor_type):
        self.dendrite = dendrite
        self.soma = soma
        self.type = receptor_type

    def is_receptor_available(self):
        return self.bound_ligand_type == None

    def activate_receptor(self):
        """ ionotropic: returns how many ions  entered the postsynaptic cell
        metabotropic: returns the current of the second messenger cascade effect
        """

        if self.receptor_type == 'ionotropic':
            return self.activate_ionotropic_receptor()
        elif self.receptor_type == 'metabotropic':
            return self.activate_metabotropic_receptor()

    def activate_ionotropic_receptor(self):
        self.bound_ligand_type = "neurtransmitter"
        return
    
    def activate_metabotropic_receptor(self):
        return
