from database.db_connect import DbConnect
class CreneauDao :

    @staticmethod
    def inserer_creneau(creneau) :
        sql = """INSERT INTO creneaux (heure_debut, heure_fin) VALUES (%s, %s)"""
        argument = (creneau.heure_debut, creneau.heure_fin)

        test = DbConnect.executer_requete(sql, argument)
        if test :
            return True
        else :
            return False
            
    @staticmethod
    def recuperer_creneau():
        sql = """SELECT * FROM creneaux"""
        resultat = DbConnect.executer_requete(sql)
        if resultat : 
            return resultat
        else :
            return None
        
    @staticmethod
    def recuperer_creneau_libre(date_) :
        sql = """SELECT c.*
        FROM creneaux c
        LEFT JOIN reservations r 
        ON c.id = r.id_creneau 
        AND r.date = %s
        WHERE r.id_creneau IS NULL"""

        resultat = DbConnect.executer_requete(sql, (date_,))
        if resultat != None:
            return resultat
        else:
            return None