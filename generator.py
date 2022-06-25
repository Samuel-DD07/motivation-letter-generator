import re
from fpdf import FPDF

def ReadingFile():
    file = open('./lettre_motication-base.txt', 'r')
    resultFile = file.read()
    file.close()

    return resultFile

def formeFichier(file, mission, profile) :
    newFile = ''
    i = 0
    while i<len(file) :
        if file[i] == '$' or file[i] == '£' :
            if file[i] == '$' and file[i+1] == str(mission) :
                while file[i] != '$' or file[i+1] != "4" :
                    i+=1
            elif file[i] == '£' and file[i+1] == str(profile) :
                while file[i] != '£' or file[i+1] != "3" :
                    i+=1
        newFile += file[i]
        i+=1

    m = 1
    while m <= 4:
        suppr = "$" + str(m)
        newFile = newFile.replace(suppr, "")
        m+=1

    m = 1
    while m <= 3:
        suppr = "£" + str(m)
        newFile = newFile.replace(suppr, "")
        m+=1

    return newFile

def SearchWordToReplace(file):
    MyWordToReplace = {}
    word = ""

    for i in file:
        if(i != " " and i != "." and i != "," and i != "\n"):
            word += i
        else:
            if "_" in word:
                MyWordToReplace[word] = "test"
            word = ""

    return MyWordToReplace

def modifTheLettreDeMotivation(dicoWord, file):
    for i in dicoWord :
        print("quel est votre :", i.replace("_", " "), "?")
        dicoWord[i] = str(input())
        file = file.replace(i, dicoWord[i])

    return file

def CreatePDF(text):
    pdf = FPDF("P", "cm", "A4")
    pdf.add_page()
    pdf.set_font("Arial", '', 10)

    LineOfMyPDF = {}
    tabWithAllOfWords = re.findall(r"[\w']+|[.:,/!?;'\n' ']", text)
    i=0
    line = ""

    for value in tabWithAllOfWords:
        if pdf.get_string_width(line) <= 17.1 and value != "\n":
            line += value
        else:
            LineOfMyPDF[i] = line
            if(len(LineOfMyPDF[i]) > 0 and LineOfMyPDF[i][0] == " "):
                LineOfMyPDF[i] = LineOfMyPDF[i].replace(" ", "", 1)
            i+=1
            line = ""
    LineOfMyPDF[i] = line

    for i in LineOfMyPDF:
        pdf.cell(40, 0.5, LineOfMyPDF[i], ln=True)

    pdf.output('Lettre_de_motivation.pdf')

CreatePDF(modifTheLettreDeMotivation(SearchWordToReplace(formeFichier(ReadingFile(), 1, 1)), formeFichier(ReadingFile(), 1, 1)))