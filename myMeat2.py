from tkinter import *
from formAjout2 import *
from tkinter import messagebox

# Initialisation des données
donnees = []

# Définition de fonction
# Fonction repas
def nouveauRepas():
    global ListeNouveauRepas
    ListeNouveauRepas = Frame(bd=20, bg="#5ce1e6")
    ListeNouveauRepas.pack(side="top")

    labelNvRepas = Label(ListeNouveauRepas, bg="#5ce1e6", font=("rockwell", 15), text="Organiser un nouveau repas", width=30, fg="white")
    labelNvRepas.grid(row=0, column=2)

    labelEvent = Label(ListeNouveauRepas, text="Titre de l'évênement", font=("rockwell", 15), width=30, fg="white", bg="#5ce1e6")
    labelEvent.grid(row=1, column=2)
    global nomEvent
    nomEvent = Entry(ListeNouveauRepas)
    nomEvent.grid(row=1, column=3)

    labelDate = Label(ListeNouveauRepas, text="Date de l'évênement", font=("rockwell", 15), width=30, fg="white", bg="#5ce1e6")
    labelDate.grid(row=2, column=2)
    global Date
    Date = Entry(ListeNouveauRepas)
    Date.grid(row=2, column=3)

    labelHeure = Label(ListeNouveauRepas, text="Heure de l'évênement", font=("rockwell", 15), width=30, fg="white", bg="#5ce1e6")
    labelHeure.grid(row=3, column=2)
    global Heure
    Heure = Entry(ListeNouveauRepas)
    Heure.grid(row=3, column=3)

    labelLieu = Label(ListeNouveauRepas, text="Lieu de l'évênement", font=("rockwell", 15), width=30, fg="white", bg="#5ce1e6")
    labelLieu.grid(row=4, column=2)
    global lieu
    lieu = Entry(ListeNouveauRepas)
    lieu.grid(row=4, column=3)

    buttonValider = Button(ListeNouveauRepas, text="Enregistrer", font=("rockwell", 15), width=15, fg="white", bg="#5ce1e6", command=lambda: [enregistrer(nomEvent.get(), Date.get(), Heure.get(), lieu.get()),alert()])
    buttonValider.grid(row=5, column=3)
    #buttonAjout = Button(ListeNouveauRepas, text="Ajouter un Participant", font=("rockwell", 15), width=20, fg="white", bg="#5ce1e6", command=lambda: ajouter_participant())
    #buttonAjout.grid(row=6, column=3)

# Fonction enregistrer
def enregistrer(titre, date, heure, lieu):
    global donnees
    # Ajouter les données à la liste existante
    donnees.append({"Titre": titre, "Date": date, "Heure": heure, "Lieu": lieu})
    
    # Afficher un message de confirmation
    print("Enregistrement réussi!")
    #if(donnees.append == TRUE):
    #    messagebox.askyesno("Enregistré", "Voulez vous continuer en ajoutant un participant ?")
    #   return

def alert():
    reponse =messagebox.askyesno("Enregistré", "Voulez vous continuer en ajoutant un participant ?")
    if reponse:
        acc()

    return

def acc():
    ListeNouveauRepas.pack_forget()
    lbl = Label(fenetre, text="Acceuil", font=("rockwell",30), fg="White",bg ="#5ce1e6",  width= 60, height=20)
    lbl.pack(side="top")

# Fonction visualiser
def visualiser(donnees):

    # Créer une listbox pour afficher les données
    listbox = Listbox(fenetre, width=50, height=15)
    listbox.pack(padx=20, pady=20)

    # Ajouter les données à la listbox
    for donnee in donnees:
        titre = donnee["Titre"]
        date = donnee["Date"]
        heure = donnee["Heure"]
        lieu = donnee["Lieu"]
        texte = f"Titre: {titre}, Date: {date}, Heure: {heure}, Lieu: {lieu}"
        listbox.insert(END, texte)

# Fonction supprimer
def supprimer_repas(donnees):
    def supprimer():
        for i in range(len(donnees) - 1, -1, -1):
            if var_checkbuttons[i].get() == 1:
                del donnees[i]
        update_listbox()

    def update_listbox():
        listbox.delete(0, END)
        for donnee in donnees:
            titre = donnee["Titre"]
            date = donnee["Date"]
            heure = donnee["Heure"]
            lieu = donnee["Lieu"]
            texte = f"Titre: {titre}, Date: {date}, Heure: {heure}, Lieu: {lieu}"
            listbox.insert(END, texte)

    root_supprimer = Tk()
    root_supprimer.title("Supprimer un repas")
    root_supprimer.geometry("400x300")
    root_supprimer.config(bg="#5CE1E6")

    frame_supprimer = Frame(root_supprimer, bg="#5CE1E6")
    frame_supprimer.pack(pady=10)

    label_supprimer = Label(frame_supprimer, text="Sélectionnez les repas à supprimer :", bg="#5CE1E6", font=("Arial", 12))
    label_supprimer.grid(row=0, column=0, padx=10, pady=5, columnspan=2)

    var_checkbuttons = []
    for i, donnee in enumerate(donnees):
        var = IntVar()
        var_checkbuttons.append(var)
        checkbutton = Checkbutton(frame_supprimer, text=f"Repas {i + 1}", variable=var, bg="#5CE1E6", font=("Arial", 10))
        checkbutton.grid(row=i+1, column=0, padx=10, pady=5, sticky="w")

    button_supprimer = Button(frame_supprimer, text="Supprimer", command=supprimer, bg="#5CE1E6", font=("Arial", 12))
    button_supprimer.grid(row=len(donnees)+1, column=0, padx=10, pady=10)

    root_supprimer.mainloop()

#Définition de la fenêtre
fenetre=Tk()
fenetre.title("mymeat")
fenetre.geometry("1500x650")
fenetre.config(bg="#5CE1E6")

# Ajout d'une image en fond d'écran
img = PhotoImage(file=r"D:\My class\L2\s2\ISI-ProgrammeWeb\ISI\projet2\projet2_AMETOWOSSI_ANTOINE_GR3\bg_buffets.png")
bgimg = Label(fenetre, image=img)
bgimg.place(relheight=1, relwidth=1)

# Titre d'accueil
acceuille = Label(fenetre, text="Bienvenue sur myMeat", font=("Rockwell", 16), fg="white", bg="#5ce1e6")
acceuille.pack(fill='x')

# Création du menu dans une frame
frameMenu = Frame(fenetre, bg="#5ce1e6", bd=6)
frameMenu.pack(side="left", fill='y')
boutonMenu = Button(frameMenu, text="MENU", font=("Rockwell", 16), bg="#5ce1e6", width=15, fg="white")
boutonMenu.grid(row=0, column=0)

# Création des boutons du menu
bouttonNouveau = Button(frameMenu, text="Nouveau", font=("Rockwell", 16), command=nouveauRepas, bg="#5ce1e6", width=15, fg="white")
bouttonNouveau.grid(row=1, column=0)
bouttonVisualiser = Button(frameMenu, text="Visualiser", font=("Rockwell", 16), bg="#5ce1e6", width=15, fg="white", command=lambda: [ListeNouveauRepas.pack_forget(), visualiser(donnees)])
bouttonVisualiser.grid(row=2, column=0)
bouttonSupprimer = Button(frameMenu, text="Supprimer", font=("Rockwell", 16), bg="#5ce1e6", width=15, fg="white", command=supprimer_repas)
bouttonSupprimer.grid(row=3, column=0)
bouttonFermer = Button(frameMenu, text="Fermer", font=("Rockwell", 16), command=fenetre.destroy, bg="#5ce1e6", width=15, fg="white")
bouttonFermer.grid(row=4, column=0)

# Visualisation de la fenêtre
fenetre.mainloop()
