from threading import Timer

# from receptor import Receptor
from potentialcontroller import PotentialController
from soma import Soma
import logger

class Synapse:
    #receptors = [Receptor] * 1000
    total_receptors = 1000
    active_receptors = 0
    neurotransmitters_in_cleft = 0
    presynaptic_axon_terminal = None
    postsynaptic_soma = Soma
    postsynaptic_dendrite = None
    potential_controller = PotentialController()

    def __init__(self, presynaptic_axon_terminal, postsynaptic_soma, postsynaptic_dendrite):
        """ connect this synapse from the presynaptic cell to the postsynaptic cell's soma """
        self.presynaptic_axon_terminal = presynaptic_axon_terminal
        self.postsynaptic_soma = postsynaptic_soma
        self.postsynaptic_dendrite = postsynaptic_dendrite
        logger.log("creating synapse between {} and {}".format(presynaptic_axon_terminal.axon.parent_neuron.id, postsynaptic_soma.parent_neuron.id))
        # for i in range(0, 999):
        #     self.receptors[i] = Receptor(postsynaptic_dendrite, postsynaptic_soma, 'ionotropic')
    
    def activate(self):
        """ activate the synapse by going through all receptors
        and trying to bind neurotransmitters in cleft
        """
        self.presynaptic_axon_terminal.release_neurotransmitters()
        postsynaptic_connection = self.postsynaptic_soma if self.postsynaptic_soma is not None else self.postsynaptic_dendrite
        if postsynaptic_connection is None:
            return

        receptors_available = self.total_receptors - self.active_receptors
        if receptors_available > self.neurotransmitters_in_cleft:
            receptors_available = self.neurotransmitters_in_cleft

        self.active_receptors += receptors_available
        if self.active_receptors > self.total_receptors:
            self.active_receptors = self.total_receptors
        
        na_change = 0.0
        if receptors_available > 0:
            na_change = self.total_receptors / receptors_available
            na_change /= 10.0

        timer_clear_receptor = Timer(0.2, self.clear_receptors, [receptors_available])
        timer_clear_receptor.start()
        logger.log("receptors active: {} and available: {}".format(self.active_receptors, receptors_available))

        # i = 0
        # active_receptors = 0
        # while self.neurotransmitters_in_cleft > 0 and i < len(self.receptors)-1:
        #     if self.receptors[i].bound_ligand_type is None:
        #         self.receptors[i].bound_ligand_type = 'neurotransmitter'
        #         self.neurotransmitters_in_cleft += 1
        #         receptor = self.receptors[i]
        #         receptor.activate_receptor(receptor)
        #         active_receptors += 1
        #     i += 1
        # na_change = 0
        # if active_receptors > 0:
        #     na_change = 1000/active_receptors
        potential_change = self.potential_controller.change_in_potential(na_change)
        postsynaptic_connection.apply_voltage_change(potential_change)
        #timeutils.set_interval(self.remove_from_cleft, 1)
        #self.remove_from_cleft()
        timer_remove_from_cleft = Timer(0.1, self.remove_from_cleft)
        timer_remove_from_cleft.start()
        #timeutils.set_interval(self.clear_receptors, 2)
        #self.clear_receptors()
        # Timer(2, self.clear_receptors)

    def remove_from_cleft(self):
        """ removes neurotransmitters from synaptic cleft
        depending on the type of neurotransmitter, run the
        neurotransmitter cleanup: reuptake, breakdown, etc.
        """
        self.presynaptic_axon_terminal.reuptake(self.neurotransmitters_in_cleft)
        self.neurotransmitters_in_cleft = 0

    def clear_receptors(self, receptors_to_enable):
        logger.log("clearing: {}".format(receptors_to_enable))
        self.active_receptors -= receptors_to_enable
        if self.active_receptors < 0:
            self.active_receptors = 0
