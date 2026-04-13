import streamlit as st
import pandas as pd

def classify_tas(sio2, alkalis):
    if pd.isna(sio2) or pd.isna(alkalis): return "Incomplete Data"
    if sio2 < 45:
        if alkalis < 3: return "Picrobasalt / Ultramafic"
        elif alkalis < 5: return "Tephrite / Basanite"
        else: return "Foidite / Nephelinite"
    elif 45 <= sio2 < 52:
        if alkalis < 5: return "Basalt"
        elif alkalis < 10: return "Trachybasalt"
        else: return "Tephrite"
    elif 52 <= sio2 < 57:
        if alkalis < 5.9: return "Basaltic Andesite"
        elif alkalis < 11: return "Basaltic Trachyandesite"
        else: return "Phonotephrite"
    elif 57 <= sio2 < 63:
        if alkalis < 5.9: return "Andesite"
        elif alkalis < 11.5: return "Trachyandesite"
        else: return "Tephriphonolite"
    elif 63 <= sio2 < 69:
        if alkalis < 8: return "Dacite"
        elif alkalis < 12: return "Trachyte / Trachydacite"
        else: return "Phonolite"
    elif sio2 >= 69:
        if alkalis < 8: return "Rhyolite"
        else: return "Trachyte / Rhyolite"
    return "Unclassified"

st.set_page_config(page_title="KSR Rock Classifier", layout="wide")
st.title("🪨 Deterministic Rock Classifier (IUGS Framework)")

if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame({
        "Sample_ID": ["Kerala_Site_01", "Kerala_Site_02"],
        "Analysis_Type": ["TAS (Chemical)", "TAS (Chemical)"],
        "SiO2_%": [51.5, 65.0],
        "Na2O_%": [2.5, 4.0],
        "K2O_%": [1.1, 3.5]
    })

col1, col2 = st.columns([1, 3])
with col1:
    new_element = st.text_input("Add new Element/Oxide column:")
    if st.button("➕ Add Column"):
        if new_element and new_element not in st.session_state.df.columns:
            st.session_state.df[new_element] = 0.0
            st.rerun()

st.subheader("Composition Data Matrix")
edited_df = st.data_editor(st.session_state.df, num_rows="dynamic", use_container_width=True)

if st.button("Run IUGS Classification Logic"):
    results = edited_df.copy()
    if "Na2O_%" in results.columns and "K2O_%" in results.columns:
        results["Total_Alkalis"] = results["Na2O_%"].fillna(0) + results["K2O_%"].fillna(0)
    
    classifications = []
    for index, row in results.iterrows():
        if row["Analysis_Type"] == "TAS (Chemical)":
            if "SiO2_%" in row and "Total_Alkalis" in row:
                classifications.append(classify_tas(row["SiO2_%"], row["Total_Alkalis"]))
            else:
                classifications.append("Missing TAS columns")
        else:
            classifications.append("Mode not supported yet")
            
    results["IUGS_Strict_Name"] = classifications
    st.dataframe(results, use_container_width=True)
    
    csv = results.to_csv(index=False).encode('utf-8')
    st.download_button("Download Dataset", data=csv, file_name="iugs_classified_samples.csv")

# --- Footer with Custom Credits ---
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray; font-size: 0.8em;'>"
    "Built with Gemini 🤖 | Engineered by iamshankar2001@gmail.com"
    "</div>", 
    unsafe_allow_html=True
)