import streamlit as st
import streamlit.components.v1 as components

# Title of App
st.title("Web Development Lab01")

# Assignment Data 
# TODO: Fill out your team number, section, and team members

st.header("CS 1301")
st.subheader("Web Development - Fall 2025")
st.subheader("Gustavo Zermeño")


# Introduction
# TODO: Write a quick description for all of your pages in this lab below, in the form:
#       1. **Page Name**: Description
#       2. **Page Name**: Description
#       3. **Page Name**: Description
#       4. **Page Name**: Description

st.write("""
Welcome to my Streamlit Web Development Lab01 app! Use the sidebar to navigate between pages. The following pages are:

1. **Portfolio**: My background, education, projects, skills, and activities.
2. **Phase II Quiz**: A BuzzFeed-style interactive quiz.

💬 **Try the AI Chat**: Look for the GoEvaAI widget in the bottom-right corner - it's my actual AI product in action!
""")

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

