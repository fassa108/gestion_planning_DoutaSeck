import getpass
class Controle:

    @staticmethod
    def demander_chaine (message) :
        while True :
            valeur = input(message).strip()
            if valeur == "" :
                print("Le champs ne peut pas etre vide!!!")
            elif valeur.isdigit() :
                print("Vous ne devez pas ecrire uniquement des chiffres!!!")
            else :
                return valeur
    def demander_entier(message):
        while True :
            valeur = input (message)
            try :
                if int(valeur) >= 0 :
                    return int(valeur)
            except (ValueError,TypeError) as e :
                print("Vous devez saisir un nombre entier positif!!!")
    @staticmethod
    def demander_mdp(message) :
        while True :
            valeur = getpass.getpass((message)).strip()
            if valeur == "" :
                print("Le champs ne peut pas etre vide!!!")
            
            else :
                
                return valeur