import sys
from pathlib import Path
import streamlit as st
sys.path.append(str(Path(__file__).resolve().parents[1] / "analysis"))
from common import query
from unit_economics import economics
from ab_test import run

st.title("Growth dashboard (simulated data)")
st.subheader("Funnel")
st.bar_chart(query("funnel").T.rename(columns={0: "users"}), sort=False)
st.subheader("Cohort retention (%)")
st.dataframe(query("retention"), hide_index=True)
st.subheader("Channel economics (USD)")
st.dataframe(economics(), hide_index=True)
st.subheader("A/B test: onboarding checklist")
a = run()
x, y, z = st.columns(3)
x.metric("Control", f"{a['control']:.1%}")
y.metric("Checklist", f"{a['checklist']:.1%}", f"{a['lift'] * 100:.1f} pts")
z.metric("p-value", f"{a['p_value']:.2g}")
st.write(f"Decision: **{a['decision']}**")
