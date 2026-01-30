#coding:utf-8



# Affectation d'une variable:
agePersonne1 = 18
agePersonne2 = "18"
prixHT = 120.34
continuerPartie1 = True


#typage dynamique de python: la fonction type()
print(type(agePersonne1))
print(type(agePersonne2))
print(type(prixHT))
print(type(continuerPartie1))
# En pyton, tt est objet meme les variables, on voit class dans le retour de lct type() 


# Afficher la valeur d'une variable avec la fonction d'affichage print()
print("Age de la personne 1:", agePersonne1, ".") # le prblm de cette affichage d'est qu'il va ajouter un espace lors de la concaténation de la chained ecarc et de la variable 

# Afficher la valeur d'une variable avec la fonction d'affichage print() et la méthode format() de la classe str
# Comme toute est objet (meme les variables), chaque objet à:
# - des propriétés ce qui le permet de le définir
# - et il a également des méthodes, c-a-d ce qu'il peut faire 
# Une chaine de carac par exple possède certaine méthode, ce sont des fonctions de classe 
# et il y a une méthode tres interessante avec les chaines de carac, qui va permettre de formatter du texte, avec la fonction format()
texte = "L'age de la personne est {} et le prix HT est de {}$"
print(texte.format(agePersonne1, prixHT)) # on evite de faire des opération de concaténation, ce qui peremt un affichage plud flexible en gérant les espaces 



# Affectation d'une varible par saisie de l'utilisateu avec la fonction input()
nom_joueur = input("Choisissez un nom de joueur: ")


# caster/convertir des données/variables avec les fonction float(), str(), bool(), int()
# l'objectf de ces fonction va etre de changer le type d'une variable 

prixHT = input("Entrez un prix HT : ") # input va tout typer en str 
print(type(prixHT))
prixHT = int(prixHT) # converssion d'un str en int 
prixTTC = prixHT + (prixHT * 20/100)
print("Prix TTC =", prixTTC)