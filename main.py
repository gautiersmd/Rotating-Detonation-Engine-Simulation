# -*- coding: utf-8 -*-
"""
Définition de notre vecteur d'état U
"""

class U : 
    
    def __init__(rho_0 , qte_de_mvtZ_0 , nrj_tot_0 , fr_mass_H2_0 , fr_mass_O2_0 , fr_mass_H2O_0):
        
        self.rho = rho_0
        self.qte_de_mvtZ= qte_de_mvtZ_0
        self.nrj_tot = nrj_tot_0
        self.fr_mass_H2 = fr_mass_H2_0
        self.fr_mass_O2 = fr_mass_O2_0
        self.fr_mass_H2O = fr_mass_H2O_0


print(U)