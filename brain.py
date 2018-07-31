from neuron import Neuron

neuron = Neuron()

print("This neuron is {}".format(neuron.type))

print("The axon's diameter is {} Micrometers and it does{} have myelin.".format(neuron.axon.diameter*1000, "" if neuron.axon.myelin else " not"))