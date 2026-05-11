import streamlit as st
import pandas as pd
import plotly.graph_objects as go

def simulate_combo(mode, opp_decks, start_mana, my_deck, my_gy_filler, start_storm, petal_loc, freeze_loc, has_reducer):
    mana_per_artifact = 3 if mode == "Lion's Eye Diamond (LED)" else 1
    mana_cost_freeze = 1 if has_reducer else 2
    
    history = []
    current_mana = start_mana
    current_my_deck = my_deck
    current_my_cemiterio = my_gy_filler 
    current_storm = start_storm
    
    opp_1, opp_2, opp_3 = opp_decks
    stop_reason = ""
    
    for cycle in range(1, 101):
        # 1. Planejamento de Mana
        mana_available = current_mana
        if cycle == 1 and petal_loc == "Campo":
            mana_available += mana_per_artifact
            
        artifacts_to_cast = max(0, (mana_cost_freeze - mana_available + mana_per_artifact - 1) // mana_per_artifact)
        
        # 2. Custo de Exílio
        if cycle == 1:
            if petal_loc == "Mão": artifacts_exile_cost = max(0, artifacts_to_cast - 1) * 3
            elif petal_loc == "Campo": artifacts_exile_cost = artifacts_to_cast * 3 
            else: artifacts_exile_cost = artifacts_to_cast * 3
            freeze_exile_cost = 0 if freeze_loc == "Mão" else 3
        else:
            artifacts_exile_cost = artifacts_to_cast * 3
            freeze_exile_cost = 3
            
        exile_needed = artifacts_exile_cost + freeze_exile_cost
        
        if current_my_cemiterio < exile_needed:
            if cycle == 1: stop_reason = f"FALHA NO ARRANQUE: Cemitério insuficiente ({current_my_cemiterio}/{exile_needed})."
            else: stop_reason = f"FALTA DE COMBUSTÍVEL: Cemitério insuficiente no Ciclo {cycle} ({current_my_cemiterio}/{exile_needed})."
            break

        # 3. Execução do Mill
        storm_at_freeze = current_storm + artifacts_to_cast
        total_copies = storm_at_freeze + 1
        
        # O alvo é manter 9 no cemitério para o próximo ciclo
        desired_self_mill = 9
        gy_after_exile = current_my_cemiterio - exile_needed
        
        needed_from_mill = max(0, desired_self_mill - gy_after_exile)
        copies_for_self = (needed_from_mill + 2) // 3
        copies_for_self = min(copies_for_self, total_copies)
        
        max_copies_from_deck = current_my_deck // 3
        if max_copies_from_deck < copies_for_self and (gy_after_exile + max_copies_from_deck * 3) < 9:
            self_mill = max_copies_from_deck * 3
            stop_reason = f"DECK ESGOTADO: Seu deck acabou no Ciclo {cycle} tentando manter o combustível."
            is_deck_out = True
        else:
            self_mill = min(copies_for_self, max_copies_from_deck) * 3
            is_deck_out = False

        copies_for_opp = total_copies - (self_mill // 3)
        mill_opponents = copies_for_opp * 3
        
        rem_copies = copies_for_opp
        m1 = min(rem_copies, (opp_1 + 2) // 3) * 3; rem_copies -= (m1 // 3)
        m2 = min(rem_copies, (opp_2 + 2) // 3) * 3; rem_copies -= (m2 // 3)
        m3 = min(rem_copies, (opp_3 + 2) // 3) * 3; rem_copies -= (m3 // 3)
        
        # 4. Atualização
        old_cem = current_my_cemiterio
        total_arts_inv = artifacts_to_cast + (1 if (cycle==1 and petal_loc=="Campo") else 0)
        current_mana = max(0, mana_available + (artifacts_to_cast * mana_per_artifact) - mana_cost_freeze)
        current_my_deck -= self_mill
        current_my_cemiterio = gy_after_exile + self_mill
        current_storm = storm_at_freeze + 1
        opp_1 -= m1; opp_2 -= m2; opp_3 -= m3
        
        history.append({
            "Ciclo": cycle, "Mana Disp": current_mana + mana_cost_freeze, "Artefatos": total_arts_inv,
            "Storm": storm_at_freeze, "Exílio (Gasto)": exile_needed, "Mill Total": total_copies * 3,
            "Self-Mill": self_mill, "Mill Oponentes": mill_opponents, "Meu Deck": current_my_deck,
            "Meu Cemitério": current_my_cemiterio, "Saldo Líquido": current_my_cemiterio - old_cem,
            "Opp1": opp_1, "Opp2": opp_2, "Opp3": opp_3
        })
        if is_deck_out: break
        if opp_1 + opp_2 + opp_3 <= 0:
            stop_reason = "VITÓRIA: Oponentes millados!"
            break
            
    return pd.DataFrame(history), stop_reason

st.set_page_config(page_title="Breach Loop Calculator", layout="wide")
st.title("🔥 Underworld Breach Combo Calculator")

with st.sidebar:
    st.header("⚙️ Configurações")
    mode = st.radio("Artefato de Mana", ["Lotus Petal", "Lion's Eye Diamond (LED)"])
    petal_loc = st.radio(f"Onde está 1x {mode}?", ["Mão", "Campo", "Cemitério"], index=2)
    freeze_loc = st.radio("Onde está o Brain Freeze?", ["Mão", "Cemitério"], index=1)
    o1 = st.number_input("Oponente 1 Deck", value=90)
    o2 = st.number_input("Oponente 2 Deck", value=90)
    o3 = st.number_input("Oponente 3 Deck", value=90)
    my_deck = st.number_input("Meu Deck", value=50)
    my_cemiterio = st.number_input("Meu Cemitério (Filler)", value=6)
    mana = st.number_input("Mana Inicial (U)", value=2)
    storm = st.number_input("Storm Inicial", value=1)
    has_reducer = st.checkbox("Redutor de Custo (Freeze custa 1)", value=False)

df, stop_msg = simulate_combo(mode, [o1, o2, o3], mana, my_deck, my_cemiterio, storm, petal_loc, freeze_loc, has_reducer)

if not df.empty:
    col1, col2, col3, col4 = st.columns(4)
    win = "VITÓRIA" in stop_msg
    col1.metric("Status", "VITÓRIA! 🎉" if win else "FALHOU ❌")
    col2.metric("Ciclos", len(df)); col3.metric("Storm Final", df["Storm"].iloc[-1] + 1); col4.metric("Meu Deck Final", df["Meu Deck"].iloc[-1])
    if not win: st.warning(f"⚠️ {stop_msg}")
    else: st.success(f"✅ {stop_msg}")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df["Ciclo"], y=df["Opp1"], name="Opp 1 Deck"))
    fig.add_trace(go.Scatter(x=df["Ciclo"], y=df["Opp2"], name="Opp 2 Deck"))
    fig.add_trace(go.Scatter(x=df["Ciclo"], y=df["Opp3"], name="Opp 3 Deck"))
    fig.add_trace(go.Scatter(x=df["Ciclo"], y=df["Meu Deck"], name="Meu Deck", line=dict(dash='dash')))
    fig.add_trace(go.Scatter(x=df["Ciclo"], y=df["Meu Cemitério"], name="Meu Cemitério", fill='tozeroy'))
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df, use_container_width=True)
else: st.error("Recursos insuficientes!")
