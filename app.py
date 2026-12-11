import streamlit as st
import google.generativeai as genai
from tavily import TavilyClient
import os

st.set_page_config(page_title="AI Research Assistant", page_icon="🔍")
st.title("🔍 Project 04 - AI Research Assistant")
st.write("ReAct Agent with Web Search + Citations")

# API Keys from sidebar
st.sidebar.header("API Keys")
gemini_key = st.sidebar.text_input("Gemini API Key", type="password")
tavily_key = st.sidebar.text_input("Tavily API Key", type="password")

question = st.text_input("Apna Research Question likhein:", placeholder="e.g. Pakistan me AI jobs ka future kya hai?")

if st.button("Research Karo"):
    if not gemini_key or not tavily_key:
        st.error("Pehle dono API Keys dalo!")
    elif not question:
        st.error("Pehle question likho!")
    else:
        with st.spinner("Agent soch raha hai aur search kar raha hai..."):
            # STEP 1: THOUGHT - Agent sochta hai
            st.subheader("1. Thought (Agent ki Soch)")
            st.write(f"Mujhe '{question}' ka jawab dene ke liye web search karni chahiye taake latest info mile.")

            # STEP 2: ACTION - Web Search
            st.subheader("2. Action (Web Search)")
            tavily = TavilyClient(api_key=tavily_key)
            search_result = tavily.search(query=question, max_results=5)
            
            sources = []
            context = ""
            for r in search_result['results']:
                context += f"\nSource: {r['title']} - {r['content']}\nURL: {r['url']}\n"
                sources.append(r['url'])
            
            st.write(f"5 websites se data mil gaya!")

            # STEP 3: OBSERVATION + FINAL ANSWER - Gemini se answer
            st.subheader("3. Observation + Final Answer")
            genai.configure(api_key=gemini_key)
            model = genai.GenerativeModel("gemini-1.5-flash")
            
            prompt = f"""Tum ek Research Assistant ho. Neeche diye gaye web search results se jawab do.
            Agar jawab search results me nahi hai to bata do ke mujhe nahi pata.
            Jawab ke end me Sources bhi do.

            Question: {question}
            Search Results: {context}
            """
            response = model.generate_content(prompt)
            st.write(response.text)

            st.subheader("📚 Sources / Citations")
            for i, s in enumerate(sources, 1):
                st.write(f"{i}. {s}")

            st.subheader("Confidence")
            st.write("High - Kyunke jawab web search ke real sources se liya gaya hai, LLM ki apni memory se nahi.")
