list_global = ["a-rouge","b-rouge","c-rouge","d-rouge","e-rouge","f-rouge","g-rouge","h-bleu","i-bleu","j-bleu","k-bleu","l-bleu","m-bleu","n-vert","o-bleu","p-bleu","m-vert"]


def Classement_lettre():

    list_rouge = []
    list_bleu = []
    
    
    for lettre in list_global:
        if "-rouge" in lettre:
            list_rouge.append(lettre)
        elif "-bleu" in lettre:
            list_bleu.append(lettre)
        else:
            print(f"the letter {lettre} is neither red nor blue")
    print(list_bleu)
    print(list_rouge)

Classement_lettre()