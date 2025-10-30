# -*- coding: utf-8 -*-
"""
@author: gauti
"""
from W import vect_W  

class Var_R_spec_mix:
    
    #constante des gaz parfait
    R = 8.314  # J·mol⁻¹·K⁻¹
    
    # Masses molaires (g/mol)
    M_H2O = 18.015
    M_H2 = 2.016
    M_O2 = 31.999
    
    # Calculs des R spécifiques
    R_spec_H2O = R / M_H2O
    R_spec_H2 = R / M_H2
    R_spec_O2 = R / M_O2
    
    R_spec_list = [R_spec_H2O, R_spec_H2, R_spec_O2]


    def __init__(self, R_spec_mix_calcule):
        self.R_spec_mix = R_spec_mix_calcule
        

    @classmethod
    def calcul_from_W(cls, w_vec: vect_W):
        
        #initialisation
        r_spec_mix_temp = 0.0
        
        #calculs
        for i in range(len(cls.R_spec_list)):
            r_spec_mix_temp += cls.R_spec_list[i] * w_vec.fr_mass_list[i]
            
        #resultat
        return cls(r_spec_mix_temp)


    def __str__(self):
        return f"Var_R_spec_mix (R_spec_mix = {self.R_spec_mix:.4f})"