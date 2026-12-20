import streamlit as st
import pandas as pd
import joblib
import shap
import matplotlib.pyplot as plt
import time

st.set_page_config(page_title="UPI Fraud Shield", page_icon="🛡️")
st.title("UPI Fraud Shield")
st.caption("KSR Datavizon | Educational simulation")
@st.cache_resource
def load_model():
    return joblib.load("fraud_model.joblib")

bundle = load_model()
model = bundle["model"]
amount = st.number_input("Amount (INR)", min_value=1.0, value=48000.0)
hour = st.slider("Transaction hour", 0, 23, 2)
new_payee = st.selectbox("New receiver?", [1, 0], format_func=lambda x: "Yes" if x else "No")
new_device = st.selectbox("New device?", [0, 1], format_func=lambda x: "Yes" if x else "No")
payer_age = st.number_input("Sender account age (days)", min_value=0, value=730)
payee_age = st.number_input("Receiver account age (days)", min_value=0, value=3)
count = st.number_input("Previous payments", min_value=0, value=20)
usual = st.number_input("Usual amount (INR)", min_value=0.01, value=2500.0)
if st.button("Check payment"):
    row = pd.DataFrame([[amount, hour, int(hour < 5), new_payee, new_device, payer_age, payee_age, count, usual if count else 0, amount/max(usual,1) if count else 0]], columns=bundle["features"])
    start = time.perf_counter()
    score = model.predict_proba(row)[0,1]
    st.caption(f"Model inference: {(time.perf_counter()-start)*1000:.2f} ms")
    st.metric("Model risk score (not calibrated probability)", f"{score:.4f}")
    if score >= bundle["block"]:
        st.error("BLOCK — simulated decision")
    elif score >= bundle["hold"]:
        st.warning("SMART HOLD — simulated decision")
    else:
        st.success("ALLOW — simulated decision")
    if score >= bundle["hold"]:
        st.write("If someone is pressuring you to pay, stop and contact your bank through official channels.")
        st.write("ఎవరైనా ఒత్తిడి చేస్తుంటే చెల్లించవద్దు. మీ బ్యాంకును సంప్రదించండి.")
    st.subheader("Why this score?")
    shap.plots.waterfall(shap.TreeExplainer(model)(row)[0], show=False)
    st.pyplot(plt.gcf())
    plt.close()
with st.expander("Historical monitor (synthetic test replay)"):
    monitor = pd.read_csv("monitor.csv")
    st.metric("Test payments", len(monitor))
    st.metric("Flagged payments", int((monitor["decision"] != "ALLOW").sum()))
    st.dataframe(monitor.tail(50), use_container_width=True)
with st.expander("Model insights"):
    st.bar_chart(pd.Series(model.feature_importances_, index=bundle["features"]))
    st.caption("Global split-count importance; not a causal explanation.")
