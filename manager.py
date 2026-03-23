import bcrypt
from datetime import datetime
import csv
from Utils import Controle
from creneaux.Creneaux_Dao import CreneauDao
from groupes.Groupes_Dao import GroupeDao
from reservations.Reservation_Dao import ReservationDao
from utilisateur.Utilisateur_Dao import UtilisateurDao
from reservations.Reservations import Reservation


class Manager :

    
    def ajouter_creneau(self, creneau) :
        succes = CreneauDao.inserer_creneau(creneau)
        if succes :
            print("Creneau ajoue avec succes!")
        else :
            print("Erreur d'ajout")
        
    

    @staticmethod
    def afficher_creneau():
        liste_creneau = CreneauDao.recuperer_creneau()
        if liste_creneau :
            for creneau in liste_creneau :
                print(f"--> ID : {creneau['id']} | Debut : {creneau['heure_debut']} | Fin : {creneau['heure_fin']}")
        else:
            print("Pas de creneau pour le moment")

    @staticmethod
    def afficher_creneau_libre(date_):
        liste_creneau = CreneauDao.recuperer_creneau_libre(date_)
        if liste_creneau :
            for creneau in liste_creneau :
                print(f"--> ID : {creneau['id']} | Debut : {creneau['heure_debut']} | Fin : {creneau['heure_fin']}")
        else:
            print("Pas de creneau libre pour le moment")

    
    
    def ajouter_groupe(self, groupe):
        succes = GroupeDao.inserer_groupe(groupe)
        if succes :
            print("Groupe ajoue avec succes!")
        else :
            print("Erreur d'ajout")

    @staticmethod
    def afficher_groupe ():
        liste_groupe = GroupeDao.recuperer_groupe()
        if liste_groupe:
            for groupe in liste_groupe:
                print(f"--> ID : {groupe['id']} | Nom : {groupe['nom']} | Responsable : {groupe['responsable']}")
        else :
            print("Aucn groupe pour le moment!")

    
    # @staticmethod
    # def enregistrer_reservation() :
    #     while True:
    #         date_ = input("Veuillez saisir la date de la reservation : ")
    #         try :
    #             date_ = datetime.strptime(date_, "%d/%m/%Y").date()
    #             now = datetime.now().date()
    #             if now <= date_ :
    #                 break
    #             else:
    #                 print("Date passee!!!")

    #         except:
    #             print("Format ou date invalide!!!")
    #             print("Respectez le format jj/mm/aaa")


    #     motif = Controle.demander_chaine("Motif")

    #     Manager.afficher_groupe()
    #     groupes = GroupeDao.recuperer_groupe()
    #     groupe = Controle.demander_entier("ID du groupe : ")

    #     Manager.afficher_creneau()
    #     creneaux = CreneauDao.recuperer_creneau_libre(date_)
    #     creneau = Controle.demander_entier("ID du creneau : ")
        

    #     testc = False
    #     for c in creneaux:
    #         if c['id'] == creneau:
    #             testc = True
    #             break

    #     testg = False
    #     for c in groupes:
    #         if c['id'] == groupe:
    #             testg = True
    #             break

    #     if testc and testg :
    #         reservations = ReservationDao.recuperer_reservation()
    #         if reservations :
    #             for r in reservations:
    #                 if r['id_creneau'] == creneau and r['date'] == date_ :
    #                     print("Erreur d'ajout!Ce creneau est indisponible a cette date!")
    #                 else :
    #                     reservation = Reservation(date_, motif, creneau, groupe)
    #                     succes = ReservationDao.inserer_reservation(reservation)

    #         else :
    #                     reservation = Reservation(date_, motif, creneau, groupe)
    #                     succes = ReservationDao.inserer_reservation(reservation)

    #     elif not testc:
    #         print("Ce creneau n'existe pas!")
    #     else:
    #         print("Ce groupe n'existe pas!")
        


    def afficher_reservation(self) :
        liste_creneau = ReservationDao.recuperer_reservation()
        if liste_creneau :
            for creneau in liste_creneau:
                print(f" --> ID : {creneau['id']} | Motif : {creneau['motif']} | Intervalle : {creneau['heure_debut']} {creneau['heure_fin']} | Groupe : {creneau['nom']} | Responsable : {creneau['responsable']}")
        else:
            print("Aucune reservations pour le moment!")
    def afficher_creneaux_libre(self,date) :
        liste = CreneauDao.recuperer_creneau_libre(date)
        if liste :
            for c in liste :
                print(f"--> ID : {c['id']} | Heure debut : {c['heure_debut']} / {c['heure_fin']}")

        else:
            print("Aucun ceneau libre pour cette date!")



    @staticmethod
    def enregistrer_reservation():
        while True:
            date_str = input("Veuillez saisir la date de la reservation (jj/mm/aaaa) : ")
            try:
                date_obj = datetime.strptime(date_str, "%d/%m/%Y").date()
                now = datetime.now().date()
                if now <= date_obj:
                    date_ = date_obj
                    break
                else:
                    print("Date passée !!!")
            except ValueError:
                print("Format ou date invalide !!!")
                print("Respectez le format jj/mm/aaaa")

        motif = Controle.demander_chaine("Motif")

        Manager.afficher_groupe()
        groupes = GroupeDao.recuperer_groupe()
        
        groupe_id = -1
        groupe_valide = False
        
        while not groupe_valide:
            groupe_id = Controle.demander_entier("ID du groupe : ")
            # On vérifie si l'ID saisi existe dans la liste des groupes
            for g in groupes:
                if g['id'] == groupe_id:
                    groupe_valide = True
                    break
            if not groupe_valide:
                print("Ce groupe n'existe pas ! Réessayez.")

        Manager.afficher_creneau_libre(date_) 
        
        creneaux_libres = CreneauDao.recuperer_creneau_libre(date_)
        
        ids_disponibles = [c['id'] for c in creneaux_libres]

        print(f"\nCreneaux disponibles pour le {date_} : {ids_disponibles}")
        print("Veuillez saisir les IDs des créneaux (séparés par une virgule, ex: 1,3,4)")

        ids_a_reserver = []

        while True:
            saisie = input("Votre choix : ")
            try:
                ids_a_reserver = [int(x.strip()) for x in saisie.split(',')]

                # --- VERIFICATION AVANT AJOUT ---
                ids_invalides = []
                for id_demande in ids_a_reserver:
                    if id_demande not in ids_disponibles:
                        ids_invalides.append(id_demande)
                
                if ids_invalides:
                    print(f"ERREUR : Les créneaux {ids_invalides} ne sont pas disponibles ou n'existent pas.")
                    print("Veuillez recommencer la saisie uniquement avec les IDs libres.")
                else:
                    break

            except ValueError:
                print("Format invalide ! Entrez juste des chiffres séparés par des virgules.")

        succes_count = 0
        
        for id_creneau in ids_a_reserver:
            reservation = Reservation(date_, motif, id_creneau, groupe_id)
            
            if ReservationDao.inserer_reservation(reservation):
                succes_count += 1
            else:
                print(f"Erreur technique lors de l'ajout du créneau {id_creneau}.")

        print(f"\nSuccès ! {succes_count} réservation(s) enregistrée(s).")






    
    def se_connecter(self, email, password) :
        users = UtilisateurDao.recuperer_user()
        # print (users)
        if users != None :
            for user in users :
                if user['email'] == email and bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
                    
                    return user
        else:
            return None
        

    def s_inscrire(self, user):
        succes = UtilisateurDao.inserer_user(user)
        if succes :
            print("Utilisateur ajoute!")
        else:
            print("Echec de l'ajout!!")

    
    def exporter_fichier_csv (self) :
        reservation = ReservationDao.recuperer_reservation()
        with open('planing_journalier.csv' , 'w') as fichier :
            pen = csv.writer(fichier)
            pen.writerow(['ID','MOTIF','DEBUT','FIN','GROUPE','RESPONSABLE'])
            for r in reservation:
                pen.writerow([r['id'],r['motif'],r['heure_debut'],r['heure_fin'],r['nom'], r['responsable']])