
from database.db_connect import DbConnect
class ReservationDao :


    @staticmethod
    def inserer_reservation(reservation) :
        sql = """INSERT INTO reservations (date, motif, id_creneau, id_groupe) VALUES (%s, %s, %s, %s)"""
        argument = (reservation.date_, reservation.motif, reservation.id_creneau, reservation.id_groupe)
        succes = DbConnect.executer_requete(sql, argument)
        if succes :
            return True
        else :
            return False
        

    @staticmethod
    def recuperer_reservation():
        sql = """SELECT r.*, c.heure_debut, c.heure_fin, g.nom, g.responsable
        FROM reservations r
        JOIN creneaux c ON r.id_creneau = c.id
        jOIN groupes g ON r.id_groupe = g.id
        ORDER BY r.id
        """
        resultat = DbConnect.executer_requete(sql)
        if resultat :
            return resultat
        else :
            return None
        