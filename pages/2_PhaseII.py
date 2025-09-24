import streamlit as st
import streamlit.components.v1 as components
from PIL import Image

st.title("Which Builder/Founder Are You?")
st.write("Answer the questions to find your builder archetype.")

col1, col2, col3 = st.columns(3)
with col1:
    st.image("Images/build.png", caption="Build")
with col2:
    st.image("Images/explore.png", caption="Explore")
with col3:
    st.image("Images/lead.png", caption="Lead")

st.write("---")

q1 = st.radio("Pick your ideal weekend project", ["Ship an AI feature", "Prototype a robot", "Launch a micro-SaaS"])  #NEW
q2 = st.multiselect("What motivates you to build?", ["Learning fast", "Helping people", "Scaling impact", "Winning competitions"])  #NEW
q3 = st.slider("How much do you enjoy rapid iteration?", 0, 10, 0)  #NEW
q4 = st.number_input("How many hours can you focus in a flow session?", min_value=0, max_value=12, value=0)  #NEW
q5 = st.selectbox("Choose your tool of choice", ["Python", "TypeScript", "SQL", "Electronics Toolkit"])  #NEW

score = 0
if q1 == "Ship an AI feature":
    score += 2
if q1 == "Prototype a robot":
    score += 1
if "Scaling impact" in q2:
    score += 2
if "Learning fast" in q2:
    score += 1
score += q3 // 3
score += min(q4, 6) // 2
if q5 in ["Python", "TypeScript"]:
    score += 1

st.write("---")

if st.button("Get Result"):  #NEW
    if score >= 6:
        st.subheader("You are the Visionary Founder")
        st.metric("Builder Score", score)  #NEW
        st.balloons()  #NEW
    elif score >= 4:
        st.subheader("You are the Product Hacker")
        st.metric("Builder Score", score)
    else:
        st.subheader("You are the Tinkerer")
        st.metric("Builder Score", score)

# GoEvaAI Widget Integration - EXTRA CREDIT CUSTOMIZATION
components.html("""
<script>
  (function(){
    try {
      var parentDoc = (window.parent && window.parent.document) ? window.parent.document : document;
      if (!parentDoc.querySelector('script[data-goeva-widget="true"]')) {
        var s = parentDoc.createElement('script');
        s.src = 'https://www.goeva.ai/widget.js';
        s.async = true;
        s.setAttribute('data-goeva-widget','true');
        s.onload = function(){
          try { if (window.parent && window.parent.goeva) { window.parent.goeva.init({ agentId: 'cca3a3c2-fa88-4e16-ba34-9a0e8d49917b', position: 'bottom-right' }); } } catch(e) { }
        };
        parentDoc.head.appendChild(s);
      }
    } catch(e) {}
  })();
</script>
""", height=0)



