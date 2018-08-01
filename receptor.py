class Receptor:
	type # ionotropic, metabotropic
	neurotransmitter_type # ACh, Glutamate, GABA, etc
	bound_ligand_type = None # neurotransmitter, agonist, antagonist

	def __init__(self, type='ionotropic'):
		self.type = type
	
	def is_receptor_available(self):
		return self.bound_ligand_type == None