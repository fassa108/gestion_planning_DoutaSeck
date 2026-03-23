from database.db_connect import DbConnect

class UtilisateurDao :


    @staticmethod
    def recuperer_user():
        sql = """SELECT * FROM utilisateurs """
        resultat = DbConnect.executer_requete(sql)
        if resultat :
            return resultat
        else:
            return None
        
    @staticmethod
    def inserer_user(user):
        sql = """INSERT INTO utilisateurs (nom, prenom, email,password) 
        VALUES (%s, %s, %s, %s)"""
        argument = (user.nom, user.prenom, user.email, user.pass_word)
        succes = DbConnect.executer_requete(sql, argument)
        if succes :
            return True
        else:
            return False
    

    