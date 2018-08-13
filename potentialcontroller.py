import math

""" ion ratio inside the cell as compared to outside """
class PotentialController:
    k_ratio = 29.6 # 148mM / 5mM
    k_i = 148 # K concentration inside the cell during resting potential
    k_o = 5 # K concentration outside the cell during resting potential
    pk = 1 # K permeability during membrane resting potential
    na_ratio = 0.07042 # 10mM / 142mM
    na_i = 10 # Na concentration inside the cell during resting potential
    na_o = 142 # Na concentration outside the cell during resting potential
    pna = 0.05  # Na permeability during membrane resting potential
    cl_ratio = 0.03883 # 4mM / 103mM
    cl_i = 4 # Cl concentration inside the cell during resting potential
    cl_o = 103 # Cl concentration outside the cell during resting potential
    pcl = 0.45  # Cl permeability during membrane resting potential
    ca_ratio = 0.0002 # 1microM / 5mM
    ca_i = 0.001 # Ca concentration inside the cell during resting potential
    ca_o = 5 # Ca concentration outside the cell during resting potential
    resting_potential = -70#calculate_resting_potential()
    
    def __init__(self):
        # change_in_na = 0.2
        # print("Resting potential: {}".format(self.resting_potential) )
        # psp = self.postsynaptic_potential(change_in_na)
        # print("PSP: {}".format(psp) )
        pass

    def goldman_equation(self, pk, k_i, k_o, pna, na_i, na_o, pcl, cl_i, cl_o):
        return 61.5*math.log10((pk*k_o + pna*na_o + pcl*cl_i)/(pk*k_i + pna*na_i + pcl*cl_o))
    
    def calculate_resting_potential(self):
        return self.goldman_equation(self.pk, self.k_i, self.k_o, self.pna, self.na_i, self.na_o, self.pcl, self.cl_i, self.cl_o)
    
    def postsynaptic_potential(self, na_change=0, cl_change=0):
        return self.goldman_equation(self.pk, self.k_i, self.k_o, self.pna+na_change, self.na_i, self.na_o, self.pcl+cl_change, self.cl_i, self.cl_o)
    
    def change_in_potential(self, na_change=0, cl_change=0):
        change_in_potential = self.postsynaptic_potential(na_change, cl_change) - self.resting_potential
        return change_in_potential
