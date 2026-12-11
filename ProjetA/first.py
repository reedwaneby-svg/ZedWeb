x = 5
y = "reed"
print(type(x))
print(type(y))
nom = [" Reed", " Zed", " Bae"]
x, y, z = nom
print(x)
print(y)
print(z)
# démonstration cours variable globale et variable locale
x = "Reed"  # variable globale

def myfunc(): # j définis ma fonction
    x = "Zed" # fonction variable locale
    print("je m'appelle " + x) # j'affiche la variable locale
myfunc() # j'appelle ma fonction
print("je m'appelle " + x) # j'affiche la variable globale

# démonstrattion cours sur le mot clé global
def myfunc(): # j définis ma fonction
    global x # je déclare la variable globale
    x = "Zed" # j'affecte une valeur à la variable globale
    
myfunc() # j'appelle ma fonction
print("je m'appelle " + x) # j'affiche la variable globale

#Types de données intégrés
#En programmation, le type de données est un concept important.
#Les variables peuvent stocker des données de différents types, et les différents types peuvent faire différentes choses.
#Obtention du type de données
#Vous pouvez obtenir le type de données de n'importe quel objet en utilisant la type()fonction :
x = 5
print(type(x))
print(x)
#En Python, le type de données est défini lors de l'affectation d'une valeur à une variable 
#Si vous souhaitez spécifier le type de données, vous pouvez utiliser les fonctions constructeurs comme int(), float(), str()etc. pour convertir la valeur en un type de données spécifique.:
x = str("Reed") # x sera de type str
y = int(20) # y sera de type int
z = float(20.5) # z sera de type float


#Nombres Python
#Il existe trois types numériques en Python :
int # entier
float # Un nombre à virgule flottante, ou « nombre flottant », est un nombre, positif ou négatif, contenant une ou plusieurs décimales.
      #Les nombres flottants peuvent également être des nombres scientifiques avec un « e » pour indiquer la puissance de 10.
      #Exemple
x = 35e3
complex # Les nombres complexes s'écrivent avec un « j » comme partie imaginaire :
        #Exemple: 3+4j
#Les variables de type numérique sont créées lorsque vous leur attribuez une valeur :
x = 1    # int
y = 2.8  # float
z = 1j   # complex
print(type(x))
print(type(y))
print(type(z))


#Conversion de type
#Vous pouvez convertir d'un type à un autre avec les méthodes int(), float(), et :complex()
#Exemple
#Convertir d'un type à un autre :
x = 1    # int
y = 2.8  # float
z = 1j   # complex
#convert from int to float:
a = float(x)
#convert from float to int:
b = int(y)
#convert from int to complex:
c = complex(x)

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))
# remarque : vous ne pouvez pas convertir les nombres complexes en d'autres types de nombres.


#Nombres aléatoires
#Python ne possède pas de random()fonction permettant de générer un nombre aléatoire,
#mais il dispose d'un module intégré appelé ` randomrandom` qui peut être utilisé à cette fin :
#random signifie aléatoire en anglais.
#exemple
import random
print(random.randrange(1, 10)) # renvoie un nombre aléatoire compris entre 1 et 10
                               # randrange() est une fonction qui renvoie un nombre aléatoire compris entre les deux nombres spécifiés.
                               # randrange signifie "random range" en anglais, ce qui signifie "plage aléatoire".
                               #  La fonction randrange() prend deux arguments : le premier argument est le nombre minimum et le deuxième argument est le nombre maximum. La fonction renvoie un nombre aléatoire compris entre ces deux nombres.


#casting ou spécification de type de donnée
#casting signifie convertir une variable d'un type de données en un autre type de données.
#Le casting est le processus de conversion d'une variable d'un type de données en un autre
#démonstration de casting
#Un **type** indique la nature d'une donnée :
10      # entier (int)
3.14    # décimal (float)
"salut" # texte (str)
# 1. `int()`
#Transforme une valeur en **nombre entier**.
x = int("25")
print(x)
# 2. `float()`
#Transforme une valeur en **nombre décimal**.
x = float("25")
print(x)
# 3. `str()`
#Transforme une valeur en **texte**.
x = str(25)
print(x)
# Pourquoi c'est utile ?
#Quand l'utilisateur écrit quelque chose avec `input()`, Python le considère comme du texte. 
age = input("Quel âge as-tu ? ")
print(age)
#Si tu tapes `15`, Python le voit comme `"15"` (texte).
#Pour le transformer en nombre :
age = int(input("Quel âge as-tu ? "))
print(age + 1)
#C'est ça que la page appelle **spécifier (ou convertir) un type de variable**.


#python strings ou chaînes de caractères
#En Python, les chaînes de caractères sont entourées soit de guillemets simples, soit de guillemets doubles.
#exemple
x = "salut"
y = 'Salut'
print(x)
print(y)
#remarque: ces deux lignes de code sont identiques. Vous pouvez utiliser des guillemets simples ou doubles, selon vos préférences.

#citation à l'intérieur des citations
#Vous pouvez utiliser des guillemets à l'intérieur d'une chaîne de caractères, à condition qu'ils ne correspondent pas aux guillemets qui entourent la chaîne :
#exemple:
print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

#Affecter une chaîne de caractères à une variable
#L'affectation d'une chaîne de caractères à une variable se fait en indiquant le nom de la variable, suivi du signe égal et de la chaîne :
#exemple:
x = "salut"
print(x)

#Chaines de caractères multi-lignes
#Vous pouvez assigner une chaîne de caractères multi-lignes à une variable en utilisant trois guillemets :
#exemple:
x = """Ceci est une chaîne de caractères
multi-lignes."""
print(x)
#Vous pouvez également utiliser trois guillemets simples :
#exemple:
x = '''Ceci est une chaîne de caractères
multi-lignes.'''
print(x)
#Remarque: dans le résultat, les sauts de ligne sont insérés à la même position que dans le code.

#Les chaînes de caractères sont des tableaux:
#Comme dans de nombreux autres langages de programmation populaires, les chaînes de caractères en Python sont des tableaux de caractères Unicode.
#Cependant, Python ne possède pas de type de données caractère ; un caractère unique est simplement une chaîne de caractères d'une longueur de 1.
#Les crochets peuvent être utilisés pour accéder aux éléments de la chaîne.
# Qu'est-ce qu'une chaîne de caractères ?
#Une chaîne de caractères (`str`) est simplement du texte.
#Exemple :
nom = "Hello, World!"

#Python voit cette chaîne comme une **suite de caractères**.
#En réalité, il la découpe comme ceci :
# | Position | Caractère |
# | -------- | --------- |
# | 0        | H         |
# | 1        | e         |
# | 2        | l         |
# | 3        | l         |
# | 4        | o         |
# | 5        | ,         |
# | 6        | espace    |
# | 7        | W         |
# | 8        | o         |
# | 9        | r         |
# | 10       | l         |
# | 11       | d         |
# | 12       | !         |
#⚠️ En programmation, **on commence toujours à compter à partir de 0**.
#Ces numéros sont appelés **indices ou positions**. Chaque caractère a un indice unique.

# Pourquoi ils disent que c'est un tableau ?
#Parce que Python range chaque caractère dans une "case".

# Les crochets `[ ]`
#Les crochets servent à demander :
#**"Donne-moi le caractère qui se trouve à cette position."**
#Par exemple :
a = "Hello, World!"
print(a[1])

#Python regarde :
0 # → H
1 # → e
2 # → l
3 # → l
#Donc il affiche : e
# Et si je mets un nombre trop grand ?
#a = "Python"
#print(a[10])
#Python répond :
IndexError #Parce que la position 10 n'existe pas.

# Pourquoi c'est utile ?
#Parce que tu peux récupérer une lettre précise.

# Tu peux même compter à l'envers !
#Python permet aussi d'utiliser des indices négatifs.
prenom = "Reed"
print(prenom[-1])

# À retenir
# Une chaîne de caractères (`str`) est une **suite de caractères**.
# Chaque caractère possède une **position** (appelée **indice**).
# Le premier caractère est toujours à la position **0**.
# Les crochets `[ ]` permettent d'accéder à un caractère précis.


#Parcourir une chaîne de caractères
#Puisque les chaînes de caractères sont des tableaux, nous pouvons parcourir les caractères d'une chaîne à l'aide d'une "for" boucle.
#exemple:
for x in "Reedwane": # signifie "pour chaque caractère x dans la chaîne 'Reedwane' "
  print(x) # j'affiche le caractère x

#Longueur d'une chaîne de caractères
#Pour obtenir la longueur d'une chaîne de caractères, utilisez la fonction intégrée len() :
#exemple:
z = "Reedwane"
print(len(z))

#Chaines de vérification
#Pour vérifier si un certain mot ou un certain caractère se trouve dans une chaîne de caractères, utilisez le mot-clé in :
#exemple:
txt = "Reedwane est un développeur"
print("développeur" in txt) # renvoie True

#Utilisez-le dans une ifdéclaration :
#exemple:
txt = "Reedwane est un développeur"
if "développeur" in txt:
  print("Oui, 'développeur' est présent.")

#cocher si non
#Pour vérifier si une certaine phrase ou un certain caractère n'est PAS présent dans une chaîne, nous pouvons utiliser le mot-clé not in.
txt = "Reedwane est un développeur"
print("professeur" not in txt) # renvoie True

#Utilisez-le dans une ifdéclaration :
txt = "Reedwane est un développeur"
if "professeur" not in txt:
  print("Oui, 'professeur' n'est pas présent.")
  #pause de python
input("Appuyez sur Entrée pour continuer...")
