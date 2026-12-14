"""Step 3: a simple chat UI. Run: streamlit run src/app.py"""
import streamlit as st
from access import load_roles
from retrieve import answer

st.set_page_config(page_title="Policy assistant", page_icon="📄")
st.title("Ask the policy assistant")
role = st.sidebar.selectbox("You are signed in as", list(load_roles()))
q = st.chat_input("Ask about refunds, leave, expenses…")
if q:
    st.chat_message("user").write(q)
    res = answer(q, role)
    with st.chat_message("assistant"):
        st.write(res["answer"])
        if res["sources"]:
            st.caption("Sources: " + ", ".join(res["sources"]))
