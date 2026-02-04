import streamlit as st
import pandas as pd

# --- 1. CONFIGURATION & STATE ---
st.set_page_config(page_title="Tracker Nutrition", page_icon="🦍", layout="wide")

# Initialisation de la mémoire (Journal)
if 'journal' not in st.session_state:
    st.session_state.journal = []

# --- 2. BASE DE DONNÉES (Même base, format [Cal, Prot, Carb] pour 100g) ---
FOOD_DB = {
    "🥩 Viandes & Volailles": {
        "Poulet (Blanc)": [165, 31, 0],
        "Poulet (Cuisse sans peau)": [170, 25, 0],
        "Dinde (Escalope)": [135, 29, 0],
        "Boeuf (Steak Haché 5%)": [125, 21, 0],
        "Boeuf (Entrecôte)": [270, 27, 0],
        "Boeuf (Bavette)": [130, 22, 0],
        "Porc (Filet Mignon)": [143, 26, 0],
        "Porc (Côte)": [240, 27, 0],
        "Canard (Magret)": [190, 25, 0],
        "Veau (Escalope)": [110, 23, 0],
        "Agneau (Gigot)": [200, 25, 0],
        "Jambon Blanc (Dégraissé)": [100, 20, 1],
        "Jambon Cru (Serrano)": [240, 30, 0],
        "Bacon (Fumé)": [270, 15, 1],
        "Lardons (Fumés)": [280, 15, 1]
    },
    "🐟 Poissons & Fruits de Mer": {
        "Saumon (Pavé)": [208, 20, 0],
        "Thon (Boîte au naturel)": [110, 25, 0],
        "Cabillaud": [80, 18, 0],
        "Colin / Merlu": [75, 16, 0],
        "Maquereau": [205, 19, 0],
        "Sardines (Huile)": [208, 25, 0],
        "Crevettes": [99, 24, 1],
        "Moules": [86, 12, 3],
        "Saint-Jacques": [88, 17, 3],
        "Truite Fumée": [150, 23, 0],
        "Tilapia": [96, 20, 0],
        "Anchois": [210, 29, 0]
    },
    "🥛 Oeufs, Produits Laitiers & Végé": {
        "Oeuf (Entier)": [140, 12, 1],
        "Blanc d'oeuf": [52, 11, 0],
        "Fromage Blanc 0%": [50, 8, 4],
        "Skyr / Yaourt Grec": [60, 10, 4],
        "Mozzarella": [280, 18, 2],
        "Cheddar": [400, 25, 1],
        "Parmesan": [431, 38, 4],
        "Lait demi-écrémé": [46, 3, 5],
        "Lait de Soja": [33, 3, 2],
        "Tofu Nature": [76, 8, 2],
        "Seitan": [120, 25, 4],
        "Tempeh": [190, 19, 9],
        "Protéine Whey (Poudre)": [370, 80, 5],
        "Protéine Végane (Poudre)": [360, 75, 5]
    },
    "🍚 Féculents & Céréales": {
        "Riz Basmati (Cuit)": [130, 3, 28],
        "Riz Complet (Cuit)": [111, 2, 23],
        "Pâtes Blanches (Cuites)": [131, 5, 25],
        "Pâtes Complètes (Cuites)": [124, 5, 26],
        "Quinoa (Cuit)": [120, 4, 21],
        "Semoule (Couscous cuit)": [112, 3, 23],
        "Boulgour (Cuit)": [83, 3, 18],
        "Sarrasin (Cuit)": [92, 3, 20],
        "Avoine (Flocons)": [370, 13, 60],
        "Muesli (Sans sucre)": [350, 10, 65],
        "Corn Flakes": [360, 7, 84],
        "Pain Blanc": [265, 9, 49],
        "Pain Complet": [250, 10, 45],
        "Wrap Tortilla": [300, 8, 50],
        "Pain de Mie": [280, 8, 50]
    },
    "🥔 Légumineuses & Tubercules": {
        "Pomme de Terre (Cuite)": [80, 2, 18],
        "Patate Douce (Cuite)": [86, 2, 20],
        "Lentilles (Cuites)": [116, 9, 20],
        "Pois Chiches (Cuits)": [164, 9, 27],
        "Haricots Rouges (Cuits)": [127, 9, 22],
        "Petits Pois (Cuits)": [81, 5, 14],
        "Maïs (Boîte)": [100, 3, 20],
        "Fèves": [60, 5, 10]
    },
    "🥦 Légumes (Peu caloriques)": {
        "Brocoli": [34, 3, 7],
        "Haricots Verts": [31, 2, 7],
        "Courgette": [17, 1, 3],
        "Épinards": [23, 3, 4],
        "Chou-fleur": [25, 2, 5],
        "Carotte": [41, 1, 10],
        "Tomate": [18, 1, 4],
        "Poivron": [20, 1, 5],
        "Champignon": [22, 3, 3],
        "Concombre": [15, 1, 3],
        "Asperge": [20, 2, 4],
        "Aubergine": [25, 1, 6],
        "Salade Verte": [15, 1, 3]
    },
    "🍎 Fruits": {
        "Banane": [89, 1, 23],
        "Pomme": [52, 0, 14],
        "Poire": [57, 0, 15],
        "Orange": [47, 1, 12],
        "Raisin": [67, 1, 17],
        "Fraises": [32, 1, 8],
        "Myrtilles": [57, 1, 14],
        "Framboises": [52, 1, 12],
        "Ananas": [50, 0, 13],
        "Kiwi": [61, 1, 15],
        "Mangue": [60, 1, 15],
        "Pastèque": [30, 0, 8],
        "Melon": [34, 1, 8],
        "Pêche": [39, 1, 10],
        "Abricot Sec": [241, 3, 63],
        "Dattes": [280, 2, 75]
    },
    "🥑 Graisses & Oléagineux (Source Lipides)": {
        "Amandes": [575, 21, 22],
        "Noix": [654, 15, 14],
        "Noix de Cajou": [553, 18, 30],
        "Beurre de Cacahuète": [588, 25, 20],
        "Avocat": [160, 2, 9],
        "Huile d'Olive": [900, 0, 0],
        "Beurre": [717, 1, 0],
        "Chocolat Noir 85%": [580, 9, 20]
    }
}

# Fonction pour déduire les lipides (Fat) mathématiquement
# 1g Fat = 9kcal, 1g Prot/Carb = 4kcal
def get_macros(name, values, quantity):
    cal_100, p_100, c_100 = values
    # Calcul lipides approximatif : (Cal - (P*4 + C*4)) / 9
    f_100 = max(0, (cal_100 - (p_100 * 4 + c_100 * 4)) / 9)
    
    ratio = quantity / 100
    return {
        "Aliment": name,
        "Quantité": f"{int(quantity)}g",
        "Calories": int(cal_100 * ratio),
        "Protéines": int(p_100 * ratio),
        "Glucides": int(c_100 * ratio),
        "Lipides": int(f_100 * ratio)
    }

# --- 3. SIDEBAR : OBJECTIFS ---
st.sidebar.header("🎯 Tes Objectifs")
target_cal = st.sidebar.number_input("Objectif Cal.", 1500, 5000, 2500, step=50)
target_prot = st.sidebar.number_input("Objectif Prot (g)", 50, 300, 180, step=5)
target_carb = st.sidebar.number_input("Objectif Glucides (g)", 50, 500, 250, step=10)
target_fat = st.sidebar.number_input("Objectif Lipides (g)", 20, 150, 80, step=5)

if st.sidebar.button("🗑️ Réinitialiser la journée"):
    st.session_state.journal = []
    st.rerun()

# --- 4. DASHBOARD (COMPTEURS) ---
st.title("🦍 Tracker Nutrition Live")

# Calcul des totaux
total_cal = sum(item['Calories'] for item in st.session_state.journal)
total_prot = sum(item['Protéines'] for item in st.session_state.journal)
total_carb = sum(item['Glucides'] for item in st.session_state.journal)
total_fat = sum(item['Lipides'] for item in st.session_state.journal)

# Affichage des métriques
col1, col2, col3, col4 = st.columns(4)
col1.metric("Calories", f"{total_cal} / {target_cal}", delta=target_cal - total_cal)
col2.metric("Protéines", f"{total_prot}g / {target_prot}g", delta=target_prot - total_prot)
col3.metric("Glucides", f"{total_carb}g / {target_carb}g", delta=target_carb - total_carb)
col4.metric("Lipides", f"{total_fat}g / {target_fat}g", delta=target_fat - total_fat)

# Barre de progression globale
st.progress(min(total_cal / target_cal, 1.0), text=f"Progression Caloric : {int((total_cal/target_cal)*100)}%")

st.divider()

# --- 5. AJOUTER UN ALIMENT ---
st.subheader("➕ Ajouter un aliment")

c1, c2, c3 = st.columns([1, 1, 1])

with c1:
    cat = st.selectbox("Catégorie", list(FOOD_DB.keys()))
with c2:
    food_name = st.selectbox("Aliment", list(FOOD_DB[cat].keys()))
    vals = FOOD_DB[cat][food_name]
with c3:
    # Si c'est un oeuf, on parle souvent en unité, sinon en grammes
    step_val = 1 if "Oeuf" in food_name else 10
    qty = st.number_input("Quantité (g ou unité)", min_value=1, value=100, step=step_val)

# Prévisualisation
preview = get_macros(food_name, vals, qty)
st.info(f"🔎 **Aperçu :** {preview['Calories']} kcal | Prot: {preview['Protéines']}g | Gluc: {preview['Glucides']}g | Lip: {preview['Lipides']}g")

if st.button("Ajouter au Journal", type="primary", use_container_width=True):
    st.session_state.journal.append(preview)
    st.success(f"{food_name} ajouté !")
    st.rerun()

# --- 6. JOURNAL DE LA JOURNÉE ---
st.divider()
st.subheader("📋 Ton Journal d'Aujourd'hui")

if len(st.session_state.journal) > 0:
    df = pd.DataFrame(st.session_state.journal)
    st.dataframe(df, use_container_width=True)
else:
    st.write("Rien mangé pour l'instant... Ajoute quelque chose !")