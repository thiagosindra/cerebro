import timeutils

import neuron
import extracellularspace
import logger

#brain_neuron = neuron.Neuron()
#brain_neuron.develop_connection()

""" manually creating neurons to check Spatial and Temporal summation """
# sensory_neuron1 = neuron.Neuron()
# sensory_neuron2 = neuron.Neuron()
# postsynaptic_neuron = extracellularspace.ExtraCellularSpace().available_neuron()
# sensory_neuron1.axon.axon_terminal.form_synapse(postsynaptic_neuron.soma, None)
# sensory_neuron2.axon.axon_terminal.form_synapse(postsynaptic_neuron.soma, None)

# try:
#     #timeutils.set_interval(brain_neuron.fire, 0.1)
#     while True:
#         raw_input("")
#         sensory_neuron1.fire()
#         sensory_neuron2.fire()
# except KeyboardInterrupt:
#     pass

def create_network():
    layer1 = [neuron.Neuron] * 10
    layer2 = [neuron.Neuron] * 6
    layer3 = [neuron.Neuron] * 3
    for x in range(9):
        layer1[x] = neuron.Neuron(1)
    for x in range(5):
        layer2[x] = neuron.Neuron(2)
    for x in range(2):
        layer3[x] = neuron.Neuron(3)

    for x in range(4):
        for y in range(2):
            layer1[x].axon.form_synapse(layer2[y].soma, None)
    for x in range(5,9):
        for y in range(3,5):
            layer1[x].axon.form_synapse(layer2[y].soma, None)

    for x in range(2):
        for y in range(1):
            layer2[x].axon.form_synapse(layer3[y].soma, None)
    for x in range(3,5):
        for y in range(2,2):
            layer2[x].axon.form_synapse(layer3[y].soma, None)

    return [ layer1, layer2, layer3]

logger.output_log = True

network = create_network()

# network[0][0].fire()
# network[0][1].fire()
# network[0][0].fire()

try:
    #timeutils.set_interval(brain_neuron.fire, 0.1)
    while True:
        input("")
        network[0][0].fire()
        network[0][1].fire()
        network[0][8].fire()
        network[0][7].fire()
except KeyboardInterrupt:
    pass