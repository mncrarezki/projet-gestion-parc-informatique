from tkinter import *
from tkinter import ttk # Nécessaire pour Combobox et Treeview
import controlleur
def demarrer_application():
    fenetre_p=Tk()
    fenetre_p.title("Gestion du parc informatique")
    fenetre_p.state('zoomed') #Pour mettre en plein ecran + resizable
    #cadre pour le titre
    cadre_titre=Frame(fenetre_p,bg="#546745")
    cadre_titre.pack(side=TOP,fill=X)
    Label(cadre_titre,text="Gestion du parc informatique",font=("Arial", 20, "bold"),relief="flat", borderwidth=5,padx=20,pady=15,bg="#546745",anchor=W,fg="white").pack(fill=X)
    #Menu
    menu_options = Menu(fenetre_p, tearoff=0)
    menu_options.add_command(label="Type",command=lambda:controlleur.action_trierliste("type",tab))
    menu_options.add_command(label="Localisation",command=lambda:controlleur.action_trierliste("localisation",tab))

    def montrer_menu():
        # Affiche le menu sous le bouton trier
        menu_options.post(btn_trier.winfo_rootx(), btn_trier.winfo_rooty()+ btn_liste.winfo_height())
    #Creer la barre d'outil
    barre = Frame(fenetre_p)
    barre.pack(side=TOP,fill=X)
    #Boutons à gauche
    btn_liste = Button(barre, text="Afficher liste",command=lambda:controlleur.action_afficher_liste(tab,btn_trier),bg="#4E351E",fg="white",relief="flat",activebackground="#6C5234", activeforeground="white",)
    btn_liste.pack(side=LEFT,padx=10, pady=5)

    btn_ajouter = Button(barre, text="Ajouter",command=lambda:controlleur.action_ajouter_equipement(fenetre_p,tab,btn_trier),bg="#4E351E",fg="white",relief="flat",activebackground="#6C5234", activeforeground="white",)
    btn_ajouter.pack(side=LEFT,padx=10, pady=5)

    btn_modif = Button(barre, text="Modifier",state=DISABLED,command=lambda:controlleur.action_modifier_equipement(fenetre_p,tab,btn_trier),bg="#6C5234",fg="white",relief="flat",activebackground="#6C5234", activeforeground="white")
    btn_modif.pack(side=LEFT,padx=10, pady=5)

    btn_suppr = Button(barre, text="Supprimer",state=DISABLED,command=lambda:controlleur.action_supprimer(tab,btn_trier),bg="#6C5234",fg="white",relief="flat",activebackground="#6C5234", activeforeground="white")
    btn_suppr.pack(side=LEFT,padx=10, pady=5)
    #Recherche à droite
    loupe = Button(barre, text="🔍",command=lambda:controlleur.action_rechercher(ent_recherche,combo_critere,tab),relief="flat")
    loupe.pack(side=RIGHT, padx=5)

    ent_recherche = Entry(barre, width=40,fg="grey")
    ent_recherche.pack(side=RIGHT, padx=5, pady=5)
    ent_recherche.insert(0,"Recherche...")
    def effacer_placeholder(event):
        if ent_recherche.get() == "Recherche...":
            ent_recherche.delete(0,END)
            ent_recherche.config(fg="black")
    def remettre_placeholder(event):
        if ent_recherche.get()=="":
            ent_recherche.insert(0,"Recherche...")
            ent_recherche.config(fg="grey")
    ent_recherche.bind("<FocusIn>",effacer_placeholder)
    ent_recherche.bind("<FocusOut>",remettre_placeholder)
    combo_critere = ttk.Combobox(barre, values=["Tous","Type", "Etat", "Localisation", "N° de serie"], width=10,state="readonly")
    combo_critere.pack(side=RIGHT, padx=5)
    #Mettre le premier critere par defaut
    combo_critere.current(0)
    Label(barre,text="Critères:",bg="#E6DCC3",font=("Arial", 10),fg="#4E351E").pack(side=RIGHT)
    def deselect_on_click(event):
        if event.widget != tab and event.widget != btn_modif and event.widget != btn_suppr:
            tab.selection_remove(tab.selection())

    #creer un cadre pour le bouton trier
    cadre_tri=Frame(fenetre_p)
    cadre_tri.pack(padx=30,fill=X,pady=(20, 0))
    btn_trier=Button(cadre_tri,text="Trier par ▾",command=montrer_menu,state=DISABLED,bg="#6C5234",fg="white",relief="flat",activebackground="#6C5234", activeforeground="white",padx=10)
    btn_trier.pack(side=LEFT,anchor=W)
    #Creer une frame pour le tableau et la scroll barre
    cadre_tab=Frame(fenetre_p)
    #expand yes permet d'utiliser tout l'espace
    cadre_tab.pack(pady=10,padx=30,expand=YES,fill=BOTH,anchor=W)
    #Creation de la scroll barre
    scroll=Scrollbar(cadre_tab)
    scroll.pack(side=RIGHT,fill=Y)
    #Creation du tableau
    colonnes=("id","type","marque","modele","num_serie","localisation","etat")
    tab=ttk.Treeview(cadre_tab,columns=colonnes,show="headings",yscrollcommand=scroll.set)
    scroll.config(command=tab.yview)
    tab.heading("type",text="Type")
    tab.heading("marque", text="Marque")
    tab.heading("modele",text="Modèle")
    tab.heading("num_serie", text="N° de Série")
    tab.heading("localisation", text="Localisation")
    tab.heading("etat", text="État")
    tab.column("id", width=0, stretch=NO)
    tab.pack(side=LEFT,expand=YES,fill=BOTH)

    fenetre_p.bind("<Button-1>", deselect_on_click)

    tab.bind("<<TreeviewSelect>>", lambda event: controlleur.gerer_activation_boutons(tab, btn_modif, btn_suppr))

    #Style du tableau
    style = ttk.Style()
    style.theme_use("clam") # Indispensable pour pouvoir colorer les en-têtes

    style.configure("Treeview.Heading",
                background="#546745",    # Le vert de ton titre
                foreground="white",      # Texte en blanc
                font=("Arial", 11, "bold"),
                relief="flat")

    style.map("Treeview.Heading", background=[('active',"#546745")])
    #Style de la fentre
    fenetre_p.config(bg="#E6DCC3")
    barre.config(bg="#E6DCC3")
    cadre_tri.config(bg="#E6DCC3")
    cadre_tab.config(bg="#E6DCC3")

    fenetre_p.mainloop()