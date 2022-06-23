def ReadingFile():
    file = open('./lettre_motication-base.txt', 'r')
    resultFile = file.read()
    file.close()

    return resultFile

nombre_de_Mission = 2
nombre_de_Profil = 4

def Traitement(file, m, p):

    if(m > 1):
        file.replace("$1", "")

    return file

print(Traitement(ReadingFile(), nombre_de_Mission, nombre_de_Profil))

# def SearchWordToReplace(file):
#     MyWordToReplace = {}
#     word = ""

#     for i in file:
#         if(i != " " and i != "." and i != "," and i != "\n"):
#             word += i
#         else:
#             if "_" in word:
#                 MyWordToReplace[word] = "test"
#             word = ""

#     return MyWordToReplace

# print(SearchWordToReplace(ReadingFile()))

# def modifTheLettreDeMotivation(dicoWord, file):
#     for i in dicoWord :
#         print("quel est votre :", i.replace("_", " "), "?")
#         dicoWord[i] = str(input())
#         file = file.replace(i, dicoWord[i])

#     fileFinale = open('./test.txt', "w")
#     fileFinale.write(file)
#     fileFinale.close()

# modifTheLettreDeMotivation(SearchWordToReplace(ReadingFile()), ReadingFile())
