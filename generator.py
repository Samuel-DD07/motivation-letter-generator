def ReadingFile():
    file = open('./lettre_motication-base.txt', 'r')
    resultFile = file.read()
    file.close()

    return resultFile

def SearchWordToReplace(file):
    MyWordToReplace = {}
    word = ""

    for i in file:
        if(i != " " and i != "." and i != ","):
            word += i
        else:
            if "_" in word:
                MyWordToReplace[word] = "test"
            word = ""

    return MyWordToReplace

def modifTheLettreDeMotivation(dicoWord, file):
    for i in dicoWord :
        print("quel est ton :", i, "?")
        dicoWord[i] = str(input())
        file = file.replace(i, dicoWord[i])

    fileFinale = open('./test.txt', "w")
    fileFinale.write(file)
    fileFinale.close()

modifTheLettreDeMotivation(SearchWordToReplace(ReadingFile()), ReadingFile())