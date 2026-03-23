class Utilisateur : 
    def __init__(self, nom, prenom, email, password, profil = 'user'):
        self.id = None
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.__password = password
        self.profil = profil

    @property
    def pass_word(self) :
        return self.__password
    
    @pass_word.setter
    def pass_word(self,new) :
        self.pass_word = new