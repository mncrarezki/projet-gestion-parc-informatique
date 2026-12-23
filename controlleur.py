import model
from tkinter import messagebox,ttk
from tkinter import *
def action_trierliste(critere,tab):
    donnée = model.trier(critere)
    #Il evite de supprimer si les items si l'utilisateur clique 2 fois
    for item in tab.get_children():
        tab.delete(item)
    for ligne in donnée:
        tab.insert('','end',values=ligne)

def action_afficher_liste(tab,btn_trier):
    donnée=model.afficher_tous()
    for item in tab.get_children():
        tab.delete(item)
    for ligne in donnée:
        tab.insert('','end',values=ligne)
    btn_trier.config(state=NORMAL,bg="#4E351E")
    

def action_ajouter_equipement(fenetre_p,tab,btn_trier):
    #Creer la fenetre secondaire
    fenetre_a=Toplevel(fenetre_p)
    fenetre_a.title("Ajouter un equipement")
    fenetre_a.geometry("400x400")
    fenetre_a.resizable(width=FALSE,height=FALSE)
    #cadre pour le titre et style
    cadre_titre=Frame(fenetre_a,bg="#546745")
    cadre_titre.pack(side=TOP,fill=X)
    Label(cadre_titre,text="Gestion du parc informatique",font=("Arial", 10, "bold"),relief="flat"
    ,padx=20,pady=15,bg="#546745",anchor=W,fg="white").pack(fill=X)
    
    #Creer un cadre pour l'alignement des champs
    cadre=Frame(fenetre_a)
    cadre.pack(padx=5,side=TOP,pady=10)


    # SIMPLIFIE: Utiliser 3 colonnes comme suggéré précédemment
    # Colonne 0: Labels
    Label(cadre, text="Type", width=12, anchor="e",bg="#E6DCC3").grid(row=0, column=0, pady=8, sticky=E,)
    Label(cadre, text="Marque", width=12, anchor="e",bg="#E6DCC3").grid(row=1, column=0, pady=8, sticky=E)
    Label(cadre, text="Modèle", width=12, anchor="e",bg="#E6DCC3").grid(row=2, column=0, pady=8, sticky=E)
    Label(cadre, text="N° de série", width=12, anchor="e",bg="#E6DCC3").grid(row=3, column=0, pady=8, sticky=E)
    Label(cadre, text="Localisation", width=12, anchor="e",bg="#E6DCC3").grid(row=4, column=0, pady=8, sticky=E)
    Label(cadre, text="Etat", width=12, anchor="e",bg="#E6DCC3").grid(row=5, column=0, pady=8, sticky=E)
    
    # Colonne 1: Étoiles rouges
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"),bg="#E6DCC3").grid(row=0, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"),bg="#E6DCC3").grid(row=1, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"),bg="#E6DCC3").grid(row=2, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"),bg="#E6DCC3").grid(row=3, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"),bg="#E6DCC3").grid(row=4, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"),bg="#E6DCC3").grid(row=5, column=1, pady=8, sticky=W)

    # Colonne 2: Widgets
    w_type = ttk.Combobox(cadre, values=["PC","Portable","Imprimante","Routeur","Ecran"], width=18)
    w_type.grid(row=0, column=2, padx=10, pady=8, sticky=W)
    
    w_marque = Entry(cadre, width=21,fg="grey")
    w_marque.grid(row=1, column=2, padx=10, pady=8, sticky=W)
    w_marque.insert(0,"Ex:Dell,Hp,Iphone...")
    def effacer_placeholder(event):
        if w_marque.get() == "Ex:Dell,Hp,Iphone...":
            w_marque.delete(0,END)
            w_marque.config(fg="black")
    def remettre_placeholder(event):
        if w_marque.get()=="":
            w_marque.insert(0,"Ex:Dell,Hp,Iphone...")
            w_marque.config(fg="grey")
    w_marque.bind("<FocusIn>",effacer_placeholder)
    w_marque.bind("<FocusOut>",remettre_placeholder)
    
    w_modele = Entry(cadre, width=21,fg="grey")
    w_modele.grid(row=2, column=2, padx=10, pady=8, sticky=W)
    w_modele.insert(0,"Ex:MacBook Air,XPS13...")
    def effacer_placeholder(event):
        if w_modele.get() == "Ex:MacBook Air,XPS13...":
            w_modele.delete(0,END)
            w_modele.config(fg="black")
    def remettre_placeholder(event):
        if w_modele.get()=="":
            w_modele.insert(0,"Ex:MacBook Air,XPS13...")
            w_modele.config(fg="grey")
    w_modele.bind("<FocusIn>",effacer_placeholder)
    w_modele.bind("<FocusOut>",remettre_placeholder)
    
    w_num_serie = Entry(cadre, width=21,fg="grey")
    w_num_serie.grid(row=3, column=2, padx=10, pady=8, sticky=W)
    w_num_serie.insert(0,"Ex:123456ABC")
    def effacer_placeholder(event):
        if w_num_serie.get() == "Ex:123456ABC":
            w_num_serie.delete(0,END)
            w_num_serie.config(fg="black")
    def remettre_placeholder(event):
        if w_num_serie.get()=="":
            w_num_serie.insert(0,"Ex:123456ABC")
            w_num_serie.config(fg="grey")
    w_num_serie.bind("<FocusIn>",effacer_placeholder)
    w_num_serie.bind("<FocusOut>",remettre_placeholder)
    
    w_localisation = ttk.Combobox(cadre, values=["Bureau","Salle","Batiment"], width=18)
    w_localisation.grid(row=4, column=2, padx=10, pady=8, sticky=W)
    
    w_etat = ttk.Combobox(cadre, values=["Operationnel","En panne","Hors Service","Preté"], width=18)
    w_etat.grid(row=5, column=2, padx=10, pady=8, sticky=W)
    #Indication
    Label(cadre, text="* champ obligatoire", fg="red", font=("Arial", 9, "italic"),bg="#E6DCC3").grid(
        row=6, column=0, columnspan=3, pady=(15,0)
    )
    #Cadre pour l'alignement des boutons
    cadre_b=Frame(fenetre_a,bg="#E6DCC3")
    cadre_b.pack(side=BOTTOM,pady=5)
     #Bouton effacer
    def reinitialiser():
        w_type.set('')
        w_marque.delete(0,END)
        w_marque.insert(0, "Ex:Dell,Hp,Iphone...")
        w_marque.config(fg="grey")
        w_modele.delete(0,END)
        w_modele.insert(0, "Ex:MacBook Air,XPS13...")
        w_modele.config(fg="grey")
        w_num_serie.delete(0,END)
        w_num_serie.insert(0, "Ex:123456ABC")
        w_num_serie.config(fg="grey")
        w_localisation.set('')
        w_etat.set('')
    Button(cadre_b,text="Effacer",command=reinitialiser,bg="#4E351E",activebackground="#6C5234", activeforeground="white",fg="white").pack(side=LEFT,padx=5)
    #Bouton de validation
    Button(cadre_b,text="Ajouter",command=lambda:valider_ajout(w_type,w_marque,w_modele,w_num_serie,w_localisation,w_etat,fenetre_a,tab,btn_trier),bg="#4E351E",activebackground="#6C5234", activeforeground="white",fg="white").pack(side=LEFT,padx=5)
    #Style de la fenetre
    fenetre_a.config(bg="#E6DCC3")
    cadre.config(bg="#E6DCC3")

   

def valider_ajout(type,marque,modele,num_serie,localisation,etat,fenetre_a,tab,btn_trier):
    #Recuperer les textes saisies
    t=type.get()
    ma=marque.get()
    mo=modele.get()
    num=num_serie.get()
    l=localisation.get()
    e=etat.get()
    if not t or not ma or not mo or not num or not e or not l:
        messagebox.showwarning("Champs vides","Attention! Tous les champs sont obligatoires")
        fenetre_a.destroy()
        return
    if model.equi_existe(num):
        messagebox.showerror("Erreur","L'equipement que vous venez d'ajouter existe deja")
        fenetre_a.destroy()
        return
    else:
        model.ajouter_equipement(t,ma,mo,num,l,e)
        messagebox.showinfo("Succès","Equipement ajouté avec succès")
        action_afficher_liste(tab,btn_trier)
        fenetre_a.destroy()

    
def gerer_activation_boutons(le_tableau, b_modif, b_suppr):
    # On regarde s'il y a au moins une ligne sélectionnée
    if le_tableau.selection():
        # On "dégrise" les boutons
        b_modif.config(state=NORMAL,bg="#4E351E")
        b_suppr.config(state=NORMAL,bg="#4E351E")
    else:
        # On les grise si rien n'est sélectionné
        b_modif.config(state=DISABLED,bg="#6C5234")
        b_suppr.config(state=DISABLED,bg="#6C5234")

def action_supprimer(tab,btn_trier):
    #Recuperer l'element selectionné
    selection=tab.selection()
    #Recuperer son numero de serie
    num_serie=tab.set(selection,"num_serie")
    rep=messagebox.askyesno("Suppression","Voulez-vous supprimer cet equipement?")
    if rep:
        model.supprimer_equipement(num_serie)
        action_afficher_liste(tab,btn_trier)
        messagebox.showinfo("Succés","Equipement supprimé avec sucées")


def action_rechercher(texte,critere,tab):
    #Recuperer le text saisi par l'utilisateur
    t=texte.get()
    #Recuperer le critère
    c=critere.get()
    #Verifier si l'utilisateur a bien choisi un critère
    if not c or c=="Tous" or t=="Rechercher":
        res=model.recherche_generique(t)
    else:
        res=model.rechercher_equipement(c,t)
    #On vide le tableau
    for item in tab.get_children():
        tab.delete(item)
    #On remplie le tableau avec les resultats de recherche
    for ligne in res:
        tab.insert('', 'end', values=ligne)

def action_modifier_equipement(fenetre_p, tab,btn_trier):
    selection = tab.selection()
    if not selection:
        messagebox.showwarning("Aucune sélection", "Veuillez sélectionner un équipement")
        return

    # Récupérer les données sélectionnées
    valeurs = tab.item(selection[0], "values")
    id_equip =valeurs[0]
    type_, marque, modele, num_serie, localisation, etat = valeurs[1:]

    # Fenêtre de modification
    fenetre_m = Toplevel(fenetre_p)
    fenetre_m.title("Modifier un équipement")
    fenetre_m.geometry("400x400") # J'ai augmenté un peu la hauteur pour laisser place au titre
    fenetre_m.resizable(False, False)
    
    # --- AJOUT DU BANDEAU VERT ICI ---
    lbl_titre = Label(fenetre_m, 
                      text="Modifier un equipement", 
                      bg="#546745",              # La couleur verte demandée
                      fg="white",                # Texte en blanc pour le contraste
                      font=("Arial", 15, "bold"),# Police grande et grasse
                      anchor="w",                # Aligne le texte à gauche (West)
                      padx=20)                   # Marge interne à gauche
    
    # On utilise ipady pour donner de l'épaisseur à la barre verte
    lbl_titre.pack(side=TOP, fill=X, ipady=15) 
    # ---------------------------------

    cadre = Frame(fenetre_m)
    cadre.pack(padx=5, pady=10)
    
    # ... (le reste de ton code avec les labels et entry) ...
     # Colonne 0: Labels
    Label(cadre, text="Type", width=12, anchor="e", bg="#E6DCC3").grid(row=0, column=0, pady=8, sticky=E)
    Label(cadre, text="Marque", width=12, anchor="e", bg="#E6DCC3").grid(row=1, column=0, pady=8, sticky=E)
    Label(cadre, text="Modèle", width=12, anchor="e", bg="#E6DCC3").grid(row=2, column=0, pady=8, sticky=E)
    Label(cadre, text="N° de série", width=12, anchor="e", bg="#E6DCC3").grid(row=3, column=0, pady=8, sticky=E)
    Label(cadre, text="Localisation", width=12, anchor="e", bg="#E6DCC3").grid(row=4, column=0, pady=8, sticky=E)
    Label(cadre, text="Etat", width=12, anchor="e", bg="#E6DCC3").grid(row=5, column=0, pady=8, sticky=E)
    
    # Colonne 1: Étoiles rouges
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"), bg="#E6DCC3").grid(row=0, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"), bg="#E6DCC3").grid(row=1, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"), bg="#E6DCC3").grid(row=2, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"), bg="#E6DCC3").grid(row=3, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"), bg="#E6DCC3").grid(row=4, column=1, pady=8, sticky=W)
    Label(cadre, text="*", fg="red", font=("Arial", 10, "bold"), bg="#E6DCC3").grid(row=5, column=1, pady=8, sticky=W)
    
    # Colonne 2: Widgets
    w_type = ttk.Combobox(cadre, values=["PC","Portable","Imprimante","Routeur","Ecran"], width=18)
    w_type.grid(row=0, column=2, padx=10, pady=8, sticky=W)
    w_type.set(type_)

    w_marque = Entry(cadre, width=21)
    w_marque.grid(row=1, column=2, padx=10, pady=8, sticky=W)
    w_marque.insert(0, marque)

    w_modele = Entry(cadre, width=21)
    w_modele.grid(row=2, column=2, padx=10, pady=8, sticky=W)
    w_modele.insert(0, modele)

    w_num_serie = Entry(cadre, width=21)
    w_num_serie.grid(row=3, column=2, padx=10, pady=8, sticky=W)
    w_num_serie.insert(0, num_serie)
    
    w_localisation = ttk.Combobox(cadre, values=["Bureau","Salle","Batiment"], width=18)
    w_localisation.grid(row=4, column=2, padx=10, pady=8, sticky=W)
    w_localisation.set(localisation)
    
    w_etat = ttk.Combobox(cadre, values=["Operationnel","En panne","Hors Service","Preté"], width=18)
    w_etat.grid(row=5, column=2, padx=10, pady=8, sticky=W)
    w_etat.set(etat)

    # Indication
    Label(cadre, text="* champ obligatoire", fg="red", font=("Arial", 9, "italic"), bg="#E6DCC3").grid(
        row=6, column=0, columnspan=3, pady=(15,0)
    )
    #Style de la fenetre

    fenetre_m.config(bg="#E6DCC3")
    cadre.config(bg="#E6DCC3")


    # 1. Création d'un cadre pour aligner les boutons en bas
    cadre_b = Frame(fenetre_m, bg="#E6DCC3") 
    cadre_b.pack(side=BOTTOM, pady=15)

    # 2. Fonction pour remettre les valeurs d'origine (Reset)
    def reinitialiser():
        w_type.set(type_)
        w_marque.delete(0, END)
        w_marque.insert(0, marque)
        w_modele.delete(0, END)
        w_modele.insert(0, modele)
        w_num_serie.delete(0, END)
        w_num_serie.insert(0, num_serie)
        w_localisation.set(localisation)
        w_etat.set(etat)

    # 3. Bouton Effacer
    # AJOUT ICI : bg="#4E352E" (Marron) et fg="white" (Texte blanc)
    Button(cadre_b, 
           text="Effacer", 
           bg="#4E352E",     # Couleur de fond du bouton
           fg="white",       # Couleur du texte
           font=("Arial",10, "bold"),
           relief="flat",
           activebackground="#6C5234",
           activeforeground="white",
           command=reinitialiser,
           width=12).pack(side=LEFT, padx=10)

    # 4. Bouton Valider modifications
    # AJOUT ICI : bg="#4E352E" (Marron) et fg="white" (Texte blanc)
    Button(cadre_b,
           text="Valider modifications",
           bg="#4E352E",     # Couleur de fond du bouton
           fg="white",       # Couleur du texte
           font=("Arial",10, "bold"),
           relief="flat",
           activebackground="#6C5234",
           activeforeground="white",
           command=lambda: valider_modification(
               id_equip, num_serie, w_type, w_marque, w_modele, w_num_serie, 
               w_localisation, w_etat, fenetre_m, tab, btn_trier
           )
    ).pack(side=LEFT, padx=10)

def valider_modification(id_equip,num_origine, type_, marque, modele, w_num,localisation, etat, fenetre, tab,btn_trier):
    t = type_.get()
    ma = marque.get()
    mo = modele.get()
    n=w_num.get()
    l = localisation.get()
    e = etat.get()

    if not t or not ma or not mo or not n or not l or not e:
        messagebox.showwarning("Erreur", "Attention! Tous les champs sont obligatoires sauf localisation")
        fenetre.destroy()
        return
    if n!= num_origine:
        if model.equi_existe(n):
            messagebox.showerror("Erreur","Attention numéro de série déja existant")
            fenetre.destroy()
            return
    else:
        model.modifier_equipement(id_equip, t, ma, mo,n, l, e)
        messagebox.showinfo("Succès", "Équipement modifié avec succès")
        action_afficher_liste(tab,btn_trier)
        fenetre.destroy()