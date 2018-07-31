from soma import Soma
from axon import Axon

class Neuron:
	type = "bypolar"
	soma = Soma 
	axon = Axon

	def __init__(self):
		self.soma = Soma()
		self.axon = Axon()