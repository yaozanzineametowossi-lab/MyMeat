from tkinter import *
from formAjout2 import *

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

    buttonValider = Button(ListeNouveauRepas, text="Enregistrer", font=("rockwell", 15), width=15, fg="white", bg="#5ce1e6", command=lambda: enregistrer(nomEvent.get(), Date.get(), Heure.get(), lieu.get()))
    buttonValider.grid(row=5, column=2)
    buttonAjout = Button(ListeNouveauRepas, text="Ajouter un Participant", font=("rockwell", 15), width=20, fg="white", bg="#5ce1e6", command=lambda: nouveauParticipant())
    buttonAjout.grid(row=5, column=3)

#fonction nouveau participant
def nouveauParticipant():
    def inscrire():
        nom = entry_nom.get().strip()
        if not nom:
            messagebox.showerror("Erreur", "Veuillez entrer un nom")
            return

        categorie = ""
        if varEntre.get():
            categorie = "Entrées"
        elif varPlat.get():
            categorie = "Plats"
        elif varDessert.get():
            categorie = "Desserts"
        elif varBoisson.get():
            categorie = "Boissons"

        if not categorie:
            messagebox.showerror("Erreur", "Veuillez sélectionner une catégorie")
            return

        quantite = entry_quantite.get().strip()
        if not quantite.isdigit():
            messagebox.showerror("Erreur", "Veuillez entrer une quantité valide")
            return

        participants.append((nom, categorie, int(quantite)))
        update_listbox()

    def update_listbox():
        listbox.delete(0, tk.END)
        for participant in participants:
            listbox.insert(tk.END, f"Nom: {participant[0]}, Catégorie: {participant[1]}, Quantité: {participant[2]}")

    participants = []
    ListeNouveauRepas.pack_forget()
    nvPart=Frame(bd=20, bg="#5ce1e6")
    nvPart.pack(side="top")
    label_nom =Label(nvPart, text="Nom:", bg="#5ce1e6", font=("Rockwell", 16))
    label_nom.grid(row=0, column=0, padx=10, pady=5, sticky="w")
    entry_nom =Entry(nvPart)
    entry_nom.grid(row=0, column=1, padx=10, pady=5)
    label_categories = tk.Label(nvPart, text="Catégorie(s):", bg="#5ce1e6", font=("Rockwell", 16))
    label_categories.grid(row=1, column=0, padx=10, pady=5, sticky="w")
    varEntre =IntVar()
    varPlat=IntVar()
    varDessert=IntVar()
    varBoisson=IntVar()
    radioEntre= tk.Radiobutton(nvPart, text="Entrées", variable=varEntre, value=1, bg="#5ce1e6")
    radioEntre.grid(row=1, column=1, padx=10, pady=5, sticky="w")
    radioPlat= tk.Radiobutton(nvPart, text="Plats", variable=varPlat, value=1, bg="#5ce1e6")
    radioPlat.grid(row=1, column=2, padx=10, pady=5, sticky="w")
    radioDessert= tk.Radiobutton(nvPart, text="Desserts", variable=varDessert, value=1, bg="#5ce1e6")
    radioDessert.grid(row=1, column=3, padx=10, pady=5, sticky="w")
    radioBoisson= tk.Radiobutton(nvPart, text="Boissons", variable=varBoisson, value=1, bg="#5ce1e6")
    radioBoisson.grid(row=1, column=1, padx=10, pady=5, sticky="w")
    label_quantite = tk.Label(nvPart, text="Quantité:", bg="turquoise", font=("Arial", 12))
    label_quantite.grid(row=2, column=0, padx=10, pady=5, sticky="w")
    entry_quantite = tk.Entry(nvPart)
    entry_quantite.grid(row=2, column=1, padx=10, pady=5)
    button_inscrire = tk.Button(nvPart, text="S'inscrire", command=inscrire, bg="white", font=("Rockwell", 12))
    button_inscrire.grid(row=3, columnspan=5, pady=10)
    label_liste = tk.Label(frame_liste, text="Liste des Participants:", bg="turquoise", font=("Rockwell", 14))
    frame_liste = tk.Frame(nvPart, bg="turquoise")
    frame_liste.pack(pady=10)
    label_liste.grid(row=0, column=0, padx=10, pady=5, sticky="w")
    listbox = tk.Listbox(frame_liste, width=50, height=10)
    listbox.grid(row=1, column=0, padx=10, pady=5)



# Fonction enregistrer
def enregistrer(titre, date, heure, lieu):
    global donnees
    # Ajouter les données à la liste existante
    donnees.append({"Titre": titre, "Date": date, "Heure": heure, "Lieu": lieu})
    
    # Afficher un message de confirmation
    print("Enregistrement réussi!")

# Fonction visualiser
def visualiser(donnees):
    # Créer une nouvelle fenêtre pour afficher les données
    fenetre_visualisation = Tk()
    fenetre_visualisation.title("Visualiser")
    fenetre_visualisation.geometry("600x400")

    # Créer une listbox pour afficher les données
    listbox = Listbox(fenetre_visualisation, width=50, height=15)
    listbox.pack(padx=20, pady=20)

    # Ajouter les données à la listbox
    for donnee in donnees:
        titre = donnee["Titre"]
        date = donnee["Date"]
        heure = donnee["Heure"]
        lieu = donnee["Lieu"]
        texte = f"Titre: {titre}, Date: {date}, Heure: {heure}, Lieu: {lieu}"
        listbox.insert(END, texte)

    fenetre_visualisation.mainloop()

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
boutonMenu = Label(frameMenu, text="MENU", font=("Rockwell", 16), bg="#5ce1e6", width=15, fg="white")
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
