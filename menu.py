from Utils import Controle
import bcrypt
from datetime import datetime
from manager import Manager
from creneaux.Creneaux import Creneau
from groupes.Groupes import Groupe
from utilisateur.Utilisateur import Utilisateur
class Menu :
    def __init__(self):
        self.manager = Manager()


    
            

    def menu_connexion(self):
        while True :
            print("1. se connecter")
            print("2. S'inscrire")
            print("3. Quitter")
            
            choix = input("Votre choix : ")

            match choix :

                case '1' :
                    email = Controle.demander_chaine("Email : ")
                    motpasse  = Controle.demander_mdp("Mot de passe : ")
                    user = self.manager.se_connecter(email, motpasse)
                    if user != None:
                        self.lancer(user)
                    else:
                        print("Email ou mot de passe incorrect!!!")

                case '2' :
                    nom = Controle.demander_chaine("Nom :")
                    prenom = Controle.demander_chaine("Prenom : ")
                    email = Controle.demander_chaine("Email : ")
                    motdepasse = Controle.demander_mdp("Mot de passe : ")
                    motdepasse = bcrypt.hashpw(motdepasse.encode('utf-8'), bcrypt.gensalt())
                    user = Utilisateur(nom, prenom, email, motdepasse)
                    self.manager.s_inscrire(user)



    def lancer(self,user) :
        print(f"Bienvenue {user['prenom']} {user['nom']}")
        print('~'*20,"GESTION PLANNING",'~'*20)
        while True :
            print("1. Ajouter un Creneau")
            print("2. Afficher les Creneaux")
            print("3. Ajouter un  groupe")
            print("4. Afficher les groupes")
            print("5. Enregistrer resevation")
            print("6. afficher Creneaux Libres")
            print("7. Aficher les reservations")
            print("8. Exporter Fichier csv")
            print("9. Quitter")
            choice = input("Choisir........: ")

            match choice  :

                case '1' :
                    
                    self.manager.ajouter_creneau()

                case '2' :
                    self.manager.afficher_creneau()

                case '3' :
                    nom = Controle.demander_chaine("Veuillez saisir le nom du groupe : ")
                    groupe = Groupe(nom)
                    self.manager.ajouter_groupe(groupe)
                case '4' :
                    self.manager.afficher_groupe()

                case '5' : 
                    self.manager.enregistrer_reservation()

                case '6' :
                    while True:
                        date_ = input("Veuillez saisir la date de la reservation : ")
                        try :
                            date_ = datetime.strptime(date_, "%d/%m/%Y").date()
                            break

                        except:
                            print("Format ou date invalide!!!")
                            print("Respectez le format jj/mm/aaa")

                    self.manager.afficher_creneau_libre(date_)

                case '7' :
                    self.manager.afficher_reservation()

                case '8' :
                    self.manager.exporter_fichier_csv()

                case '9' :
                    exit()

                case _:
                    print("Choix invalide !!!")


menu = Menu()
menu.menu_connexion()