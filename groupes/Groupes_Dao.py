from database.db_connect import DbConnect
class GroupeDao :

    @staticmethod
    def inserer_groupe(groupe):
        sql = """INSERT INTO groupes (nom, responsable) VALUES(%s)"""
        argument = (groupe.nom, groupe.responsable)
        test = DbConnect.executer_requete(sql,argument)
        if test :
            return True
        else :
            return False
        
    @staticmethod
    def recuperer_groupe() :
        sql = """SELECT * FROM groupes"""
        resultat = DbConnect.executer_requete(sql)
        if resultat:
            return resultat
        else :
            return None
        