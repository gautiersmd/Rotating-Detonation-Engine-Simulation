# -*- coding: utf-8 -*-

class vect_U: 
    """Contient les variables conservatives (U)."""
    
    def __init__(self, rho_0, qte_de_mvt_0, nrj_tot_0, fr_mass_H2_0, fr_mass_O2_0, fr_mass_H2O_0):
        
        self.rho_U = rho_0
        self.qte_de_mvt = qte_de_mvt_0
        self.nrj_tot = nrj_tot_0
        self.fr_mass_H2 = fr_mass_H2_0
        self.fr_mass_O2 = fr_mass_O2_0
        self.fr_mass_H2O = fr_mass_H2O_0

    # MÉTHODE CORRIGÉE utilisant les f-strings pour la représentation lisible
    def __str__(self):
        # Utilisation des f-strings pour insérer les attributs directement dans la chaîne.
        return (
            f"U(rho={self.rho} / qte_de_mvt={self.qte_de_mvt} / nrj_tot={self.nrj_tot} / "
            f"fr_mass_H2={self.fr_mass_H2} / fr_mass_O2={self.fr_mass_O2} / fr_mass_H2O={self.fr_mass_H2O})"
        )

# Le code d'exécution (instanciation et affichage) doit être hors de la définition de la classe.
if __name__ == "__main__":
    
    U = vect_U(rho_0=55, qte_de_mvt_0=11, nrj_tot_0=12, 
               fr_mass_H2_0=55, fr_mass_O2_0=22, fr_mass_H2O_0=11)
    
