import tkinter as tk
from tkinter import messagebox

def ajouter_participant():
    def inscrire():
        nom = entry_nom.get().strip()
        if not nom:
            messagebox.showerror("Erreur", "Veuillez entrer un nom")
            return

        categorie = ""
        if var_entree.get():
            categorie = "Entrées"
        elif var_plat.get():
            categorie = "Plats"
        elif var_dessert.get():
            categorie = "Desserts"
        elif var_boisson.get():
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

    root = tk.Tk()
    root.title("Formulaire d'ajout de participant")
    root.geometry("600x400")
    root.configure(bg="turquoise")

    label = tk.Label(root, text="Bienvenue à l'organisation du repas pour la promo!", bg="turquoise", font=("Arial", 16))
    label.pack(pady=10)

    frame = tk.Frame(root, bg="turquoise")
    frame.pack(pady=10)

    label_nom = tk.Label(frame, text="Nom:", bg="turquoise", font=("Arial", 12))
    label_nom.grid(row=0, column=0, padx=10, pady=5, sticky="w")
    entry_nom = tk.Entry(frame)
    entry_nom.grid(row=0, column=1, padx=10, pady=5)

    label_categories = tk.Label(frame, text="Catégorie(s):", bg="turquoise", font=("Arial", 12))
    label_categories.grid(row=1, column=0, padx=10, pady=5, sticky="w")

    var_entree = tk.IntVar()
    var_plat = tk.IntVar()
    var_dessert = tk.IntVar()
    var_boisson = tk.IntVar()

    radio_entree = tk.Radiobutton(frame, text="Entrées", variable=var_entree, value=1, bg="turquoise")
    radio_entree.grid(row=1, column=1, padx=10, pady=5, sticky="w")
    radio_plat = tk.Radiobutton(frame, text="Plats", variable=var_plat, value=1, bg="turquoise")
    radio_plat.grid(row=1, column=2, padx=10, pady=5, sticky="w")
    radio_dessert = tk.Radiobutton(frame, text="Desserts", variable=var_dessert, value=1, bg="turquoise")
    radio_dessert.grid(row=1, column=3, padx=10, pady=5, sticky="w")
    radio_boisson = tk.Radiobutton(frame, text="Boissons", variable=var_boisson, value=1, bg="turquoise")
    radio_boisson.grid(row=1, column=4, padx=10, pady=5, sticky="w")

    label_quantite = tk.Label(frame, text="Quantité:", bg="turquoise", font=("Arial", 12))
    label_quantite.grid(row=2, column=0, padx=10, pady=5, sticky="w")
    entry_quantite = tk.Entry(frame)
    entry_quantite.grid(row=2, column=1, padx=10, pady=5)

    button_inscrire = tk.Button(frame, text="S'inscrire", command=inscrire, bg="white", font=("Arial", 12))
    button_inscrire.grid(row=3, columnspan=5, pady=10)

    frame_liste = tk.Frame(root, bg="turquoise")
    frame_liste.pack(pady=10)

    label_liste = tk.Label(frame_liste, text="Liste des Participants:", bg="turquoise", font=("Arial", 14))
    label_liste.grid(row=0, column=0, padx=10, pady=5, sticky="w")

    listbox = tk.Listbox(frame_liste, width=50, height=10)
    listbox.grid(row=1, column=0, padx=10, pady=5)

    root.mainloop()

# Utilisation de la fonction pour ajouter des participants
#ajouter_participant()

