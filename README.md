# 🏦 Tableau de Bord Power BI — Analyse du Risque de Crédit & NPL (Maroc)

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-Modeling-blue?style=for-the-badge)

## 📌 Contexte & Objectif
Ce projet de **Business Intelligence (BI)** propose un tableau de bord interactif conçu avec **Power BI Desktop** pour le pilotage d'un portefeuille de crédits bancaires au Maroc.

L'objectif est de permettre à la **Direction Générale** et au **Risk Manager** de suivre les encours, d'identifier les agences et secteurs à fort risque, et de surveiller l'évolution des **prêts non performants (NPL / Taux de défaut)**.

---

## 📊 Aperçu du Tableau de Bord

### Page 1 : Vue Exécutive
Suivi global du portefeuille : encours total, nombre de crédits, montant moyen, taux de défaut, évolution mensuelle et répartition par agence/région avec segments interactifs.

![Vue Exécutive](images/page1_vue_executive.png)

### Page 2 : Analyse du Risque & NPL
Zoom sur le risque de crédit : taux de défaut par secteur d'activité, matrice de risque (heatmap) par agence et type de crédit, et tableau détaillé des dossiers en défaut.

![Analyse du Risque](images/page2_analyse_risque.png)

---

## 🗄️ Architecture des Données (Modèle en Étoile / Star Schema)
Les données ont été générées de manière synthétique via un script **Python (`generate_bank_data.py`)** afin de simuler un réseau bancaire marocain structuré autour de **3 tables relationnelles (`1-to-Many`)** :

| Table | Rôle | Volume | Colonnes clés |
| :--- | :--- | :--- | :--- |
| **`Fact_Credits.csv`** | Table de faits | 2 000 crédits | `Credit_ID`, `Client_ID`, `Agence_ID`, `Date_Octroi`, `Type_Credit`, `Montant_MAD`, `Taux_Interet`, `Duree_Mois`, `Statut` |
| **`Dim_Clients.csv`** | Dimension | 800 clients | `Client_ID`, `Age`, `Revenu_Mensuel_MAD`, `Secteur_Activite`, `Situation_Familiale`, `Ville` |
| **`Dim_Agences.csv`** | Dimension | 12 agences | `Agence_ID`, `Nom_Agence`, `Region`, `Directeur` |

---

## 🧮 Mesures DAX Clés

```dax
Total_Credits_MAD = SUM(Fact_Credits[Montant_MAD])

Nb_Credits = COUNTROWS(Fact_Credits)

Montant_Moyen_MAD = AVERAGE(Fact_Credits[Montant_MAD])

Montant_Defaut_MAD = CALCULATE([Total_Credits_MAD], Fact_Credits[Statut] = "En défaut")

Taux_Defaut = DIVIDE([Montant_Defaut_MAD], [Total_Credits_MAD], 0)

Taux_Interet_Moyen = AVERAGE(Fact_Credits[Taux_Interet])
```

---

## 🔍 Principaux Enseignements (Insights)
* **Risque global :** Le taux de défaut global s'établit à **8 %**, pour un encours total en défaut de **59 903 294 MAD**.
* **Par secteur d'activité :** Les **Commerçants / TNS** présentent le taux de défaut le plus élevé (supérieur à **10 %**), suivis du secteur **Privé (Salarié)**, tandis que le secteur **Public / Fonctionnaire** affiche le profil le moins risqué (environ **5 %**).
* **Par agence :** La matrice de risque met en évidence des foyers de défaut plus marqués au sein de **Casablanca Derb Omar (16 %)**, **Oujda Mohammed V (14 %)** et **Marrakech Guéliz (13 %)**, nécessitant un renforcement du suivi de recouvrement.

---

## 📁 Structure du Dépôt

```text
├── images/
│   ├── page1_vue_executive.png
│   └── page2_analyse_risque.png
├── data/
│   ├── Dim_Agences.csv
│   ├── Dim_Clients.csv
│   └── Fact_Credits.csv
├── generate_bank_data.py
├── Analyse_Risque_Credit_Maroc.pbix
└── README.md
```

---

## 🚀 Comment utiliser ce projet
1. Cloner ce dépôt sur votre machine.
2. Ouvrir le fichier `.pbix` avec **Power BI Desktop**.
3. (Optionnel) Exécuter `python generate_bank_data.py` pour régénérer les jeux de données CSV.

---

## 👤 Auteur
**EL HAJJAOUI FARID**  
Master d'Excellence en Banque, Finance et Actuariat — Fès, Maroc
