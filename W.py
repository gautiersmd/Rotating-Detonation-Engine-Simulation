from U import vect_U
from R_spec_mix import Var_R_spec_mix

class vect_W:
    """Contient les variables primitives (W)."""
    
    def __init__(self, rho_W, u, p, T, e, fr_mass_H2_W, fr_mass_O2_W, fr_mass_H2O_W,fr_mass_list):
    
        self.rho_W = rho_W
        self.u = u
        self.p = p
        self.T = T
        self.e = e
        self.fr_mass_H2_W = fr_mass_H2_W
        self.fr_mass_O2_W = fr_mass_O2_W
        self.fr_mass_H2O_W = fr_mass_H2O_W
        self.fr_mass_list = fr_mass_list
        
        
    @classmethod
    def U_to_W(cls, u_vec: vect_U, RSpecMix: Var_R_spec_mix):
        
        """
        Un constructeur alternatif qui crée un VecteurW
        à partir d'un objet VecteurU.
        """
        
        # 1-Masse volumique
        rho_W = u_vec.rho_U;
        
        # 2-Vitesse
        u = u_vec.qte_de_mvt / rho_W
        
        #4-Température
        T = 0.0  
        
        # 3-Pression
        p = rho_W * RSpecMix.R_spec_mix * T
    
        #5-energie
        e = 0.0  
        
        # 6-Fractions massiques
        fr_mass_H2O_W = u_vec.fr_mass_H2O / rho_W
        fr_mass_H2_W = u_vec.fr_mass_H2 / rho_W
        fr_mass_O2_W = u_vec.fr_mass_O2 / rho_W
        fr_mass_list = [fr_mass_H2O_W, fr_mass_H2_W, fr_mass_O2_W]
        
        
        return cls(
            rho_W=rho_W,
            u=u,
            p=p,
            T=T,
            e=e,
            fr_mass_H2_W = fr_mass_H2_W,
            fr_mass_O2_W = fr_mass_O2_W,
            fr_mass_H2O_W = fr_mass_H2O_W,
            fr_mass_list = fr_mass_list
        )
    
    def __str__(self):
        return f"W(rho_W={self.rho:.2f}, u={self.u:.2f}, p={self.p:.2f},T={self.T:.2f}, e={self.e:.2f}, fr_mass_list={self.fr_mass_list:.2f})"
    
    
    
    