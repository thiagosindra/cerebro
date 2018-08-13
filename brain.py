import timeutils

import neuron

brain_neuron = neuron.Neuron()
brain_neuron.develop_connection()
try:
    timeutils.set_interval(brain_neuron.fire, 0.1)
except KeyboardInterrupt:
    pass
