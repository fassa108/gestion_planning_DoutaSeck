class Reservation :
    def __init__(self, date_, motif, id_creneau, id_groupe, etat = 'valide') :
        self.id = None
        self.date_ = date_
        self.motif = motif
        self.id_creneau = id_creneau
        self.id_groupe = id_groupe
        self.etat = etat


    
        