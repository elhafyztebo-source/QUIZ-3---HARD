# ------------------------------------------------------
# -- Dans ce quiz, tu dois :  --------------------------
# -- corriger les erreurs de logique  ------------------
# -- corriger les erreurs de syntaxe -------------------
# -- faire fonctionner les trois fonctions ensemble  ---
# -- écrire 2–3 lignes de commentaires par fonction  ---
# -- ne pas écrire un roman, juste l’essentiel ---------
# ------------------------------------------------------

# QUIZ 3 - HARD 🔥

def clean_list(values):
    cleaned = []
    for v in values:
        if v is None:
            continue  # ignorer None
        elif v == 0:
            cleaned.append("zero")  # ici le bug: avant 0 devenait 0*2 → faux
        else:
            cleaned.append(v * 2)  # doubler les nombres
    return cleaned  # corriger le nom de variable


def average(values):
    total = 0
    count = 0
    for x in values:
        if isinstance(x, str):
            continue  # éviter erreur int + str
        total += x
        count += 1
    return total / count  # corriger value → values


def process(values):
    step1 = clean_list(values)
    step2 = average(step1)
    if step2 > 10:
        print("High average:", step2)  # utiliser virgule pour éviter erreur
    else:
        print("Low average:", step2)
    return step2


print(process([2, None, 5, 0, 3]))



# ------------------------------------------------------
# -- Dans ce quiz, tu dois :  --------------------------
# -- corriger les erreurs de logique  ------------------
# -- corriger les erreurs de syntaxe -------------------
# -- faire fonctionner les trois fonctions ensemble  ---
# -- écrire 2–3 lignes de commentaires par fonction  ---
# -- ne pas écrire un roman, juste l’essentiel ---------
# ------------------------------------------------------


#Test

# # QUIZ 3 - HARD 🔥

# def clean_list(values):
#     cleaned = []
#     for v in values:
#         if v is None:
#            continue
#         elif v == 0: #ici on peut ecrir 2Methode  1er methode elif v is not None: 2eme elif v == 0:
#             cleaned.append("zero")
#         else:
#              cleaned.append(v * 2)
#     return cleaned #ici le erreur c'est celan faut ecrir cleaned le nom de varibles pas celan


# def average(values):
#     total = 0
#     for x in values:
#         total = total + x
#     return total / len(values) #ici le erreur juts un letters values pas value


# def process(values):
#     step1 = clean_list(values)
#     step2 = average(step1)
#     if step2 > 10:
#         print(step2) # on peut pas additoner nombre au float avec "High average:", string
#     else:
#         print(step2) #ici la meme chose on peut pas additioner nombre au float avec "Low average:" + 
#     return step2


# print(process([2, None, 5, 0, 3]))

# #le resultat 5.0
# # ---------- 5.0

