import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# باش تبقى نفس الأرقام في كل مرة تشغّل السكريبت
np.random.seed(42)

# ==========================================
# 1. جدول الوكالات (Dim_Agences) - 12 وكالة
# ==========================================
agences_data = [
    ("AG01", "Fès Centre", "Fès-Meknès", "Amine El Idrissi"),
    ("AG02", "Fès Dhar El Mahraz", "Fès-Meknès", "Salma Bennani"),
    ("AG03", "Meknès Hamria", "Fès-Meknès", "Youssef Tazi"),
    ("AG04", "Casablanca Maarif", "Casablanca-Settat", "Karim Alaoui"),
    ("AG05", "Casablanca Ain Diab", "Casablanca-Settat", "Nadia Fassi"),
    ("AG06", "Casablanca Derb Omar", "Casablanca-Settat", "Omar Chraibi"),
    ("AG07", "Rabat Agdal", "Rabat-Salé-Kénitra", "Hassan Berrada"),
    ("AG08", "Rabat Hay Riad", "Rabat-Salé-Kénitra", "Zineb Mansouri"),
    ("AG09", "Marrakech Guéliz", "Marrakech-Safi", "Rachid Kabbaj"),
    ("AG10", "Tanger Iberia", "Tanger-Tétouan-Al Hoceïma", "Sanae El Amrani"),
    ("AG11", "Agadir Marina", "Souss-Massa", "Tariq Benjelloun"),
    ("AG12", "Oujda Mohammed V", "Oriental", "Meryem Ouazzani")
]
df_agences = pd.DataFrame(agences_data, columns=["Agence_ID", "Nom_Agence", "Region", "Directeur"])

# ==========================================
# 2. جدول العملاء (Dim_Clients) - 800 عميل
# ==========================================
n_clients = 800
client_ids = [f"CL{str(i).zfill(4)}" for i in range(1, n_clients + 1)]
secteurs = ["Public / Fonctionnaire", "Privé (Salarié)", "Commerçant / TNS", "Profession Libérale", "Retraité"]
situations = ["Célibataire", "Marié(e)", "Divorcé(e)"]
villes = ["Fès", "Meknès", "Casablanca", "Rabat", "Marrakech", "Tanger", "Agadir", "Oujda"]

revenus = []
secteur_choices = np.random.choice(secteurs, n_clients, p=[0.30, 0.35, 0.15, 0.10, 0.10])
for sec in secteur_choices:
    if sec == "Profession Libérale":
        revenus.append(np.random.randint(15000, 50000))
    elif sec == "Public / Fonctionnaire":
        revenus.append(np.random.randint(5500, 18000))
    elif sec == "Commerçant / TNS":
        revenus.append(np.random.randint(4500, 30000))
    elif sec == "Retraité":
        revenus.append(np.random.randint(3500, 12000))
    else:
        revenus.append(np.random.randint(4000, 22000))

df_clients = pd.DataFrame({
    "Client_ID": client_ids,
    "Age": np.random.randint(23, 68, n_clients),
    "Revenu_Mensuel_MAD": revenus,
    "Secteur_Activite": secteur_choices,
    "Situation_Familiale": np.random.choice(situations, n_clients, p=[0.35, 0.55, 0.10]),
    "Ville": np.random.choice(villes, n_clients)
})

# ==========================================
# 3. جدول القروض (Fact_Credits) - 2000 قرض
# ==========================================
n_credits = 2000
credit_ids = [f"CR{str(i).zfill(5)}" for i in range(1, n_credits + 1)]
types_credit = ["Immobilier", "Consommation", "Auto", "Investissement"]
start_date = datetime(2024, 1, 1)
dates = [start_date + timedelta(days=int(d)) for d in np.random.randint(0, 730, n_credits)]

chosen_types = np.random.choice(types_credit, n_credits, p=[0.30, 0.40, 0.20, 0.10])
chosen_clients = np.random.choice(client_ids, n_credits)
chosen_agences = np.random.choice(df_agences["Agence_ID"], n_credits)

montants = []
taux = []
durees = []
statuts = []

# ربط واقعي: كل نوع قرض عندو المبلغ، المدة، الفائدة، ونسبة خطر مختلفة
for t, ag in zip(chosen_types, chosen_agences):
    if t == "Immobilier":
        montants.append(np.random.randint(250000, 1500000))
        taux.append(round(np.random.uniform(4.2, 5.5), 2))
        durees.append(np.random.choice([120, 180, 240, 300]))
    elif t == "Consommation":
        montants.append(np.random.randint(15000, 150000))
        taux.append(round(np.random.uniform(6.5, 9.5), 2))
        durees.append(np.random.choice([12, 24, 36, 48, 60]))
    elif t == "Auto":
        montants.append(np.random.randint(80000, 350000))
        taux.append(round(np.random.uniform(5.2, 6.8), 2))
        durees.append(np.random.choice([36, 48, 60, 72]))
    else: # Investissement
        montants.append(np.random.randint(100000, 800000))
        taux.append(round(np.random.uniform(5.5, 7.8), 2))
        durees.append(np.random.choice([60, 84, 120]))

    # محاكاة نسبة تعثر أعلى شوية في بعض الوكالات باش يبان التحليل في الـ Dashboard
    if ag in ["AG03", "AG06", "AG12"]:
        prob_defaut = 0.14
    else:
        prob_defaut = 0.06
    statuts.append(np.random.choice(["Actif", "Remboursé", "En défaut"], p=[0.65 - prob_defaut, 0.35, prob_defaut]))

df_credits = pd.DataFrame({
    "Credit_ID": credit_ids,
    "Client_ID": chosen_clients,
    "Agence_ID": chosen_agences,
    "Date_Octroi": [d.strftime("%Y-%m-%d") for d in dates],
    "Type_Credit": chosen_types,
    "Montant_MAD": montants,
    "Taux_Interet": taux,
    "Duree_Mois": durees,
    "Statut": statuts
})

# حفظ الملفات الثلاثة بصيغة CSV (مع UTF-8 باش تبان الحروف الفرنسية مزيان في Power BI)
df_agences.to_csv("Dim_Agences.csv", index=False, encoding="utf-8-sig")
df_clients.to_csv("Dim_Clients.csv", index=False, encoding="utf-8-sig")
df_credits.to_csv("Fact_Credits.csv", index=False, encoding="utf-8-sig")

print("✅ تم توليد الملفات الثلاثة بنجاح:")
print(f"- Dim_Agences.csv : {len(df_agences)} وكالة")
print(f"- Dim_Clients.csv : {len(df_clients)} عميل")
print(f"- Fact_Credits.csv : {len(df_credits)} قرض")