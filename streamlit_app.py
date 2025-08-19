
import streamlit as st

st.set_page_config(page_title="Poker GTO Helper", layout="wide")

# Sidebar toggle for strategy mode
STRICT_GTO = st.sidebar.toggle("Strict GTO (no exploits / no ICM)", value=True)
st.session_state.strict_gto = STRICT_GTO

st.title("Poker Tournament Decision Helper")
st.write("This app suggests decisions based on either **Strict GTO** or **Exploit + ICM mode**.")

# Example hand input
hero_hand = st.selectbox("Select your hand:", ["AA", "KK", "QQ", "JJ", "TT", "AKs", "AQs", "AJs", "ATs", "KQs"])
position = st.selectbox("Position:", ["UTG", "MP", "CO", "BTN", "SB", "BB"])
stack_bb = st.slider("Stack (BB):", 1, 200, 40)

# Mock decision logic (replace with real GTO calc)
def gto_decision(hand, pos, stack, strict=True):
    if strict:
        return {"Raise": 0.7, "Call": 0.2, "Fold": 0.1}
    else:
        return {"Raise": 0.55, "Call": 0.25, "Fold": 0.2}

result = gto_decision(hero_hand, position, stack_bb, STRICT_GTO)

st.subheader("Decision Recommendation")
best_action = max(result, key=result.get)
st.success(f"Best Action: **{best_action}** ({result[best_action]*100:.1f}%)")

st.write("### Full Mix:")
st.json(result)
