import timeutils

import neuron
import extracellularspace

#brain_neuron = neuron.Neuron()
#brain_neuron.develop_connection()

""" manually creating neurons to check Spatial and Temporal summation """
sensory_neuron1 = neuron.Neuron()
sensory_neuron2 = neuron.Neuron()
postsynaptic_neuron = extracellularspace.ExtraCellularSpace().available_neuron()
sensory_neuron1.axon.axon_terminal.form_synapse(postsynaptic_neuron.soma, None)
sensory_neuron2.axon.axon_terminal.form_synapse(postsynaptic_neuron.soma, None)

try:
    #timeutils.set_interval(brain_neuron.fire, 0.1)
    while True:
        raw_input("")
        sensory_neuron1.fire()
        sensory_neuron2.fire()
except KeyboardInterrupt:
    pass
