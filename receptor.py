class Receptor:
	receptor_type = "ionotropic" # ionotropic, metabotropic
	neurotransmitter_type = None # ACh, Glutamate, GABA, etc
	bound_ligand_type = None # neurotransmitter, agonist, antagonist

	def __init__(self, receptor_type="ionotropic"):
		self.type = receptor_type
	
	def is_receptor_available(self):
		return self.bound_ligand_type == None