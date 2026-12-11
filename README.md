# Project 04 - AI Research Assistant Agent

## Kya hai ye?
Ye ek ReAct Agent hai jo user ke sawal ka jawab Google jaisi web search se dhoond kar deta hai, apni memory se nahi.

## Kaise kaam karta hai? (ReAct Loop)
1.  **Thought:** Agent sochta hai ke mujhe search karni chahiye
2.  **Action:** Tavily se web search karta hai (5 websites)
3.  **Observation:** Search results ko parhta hai
4.  **Final Answer:** Gemini se jawab banata hai with Sources + Confidence

## Features
- Web Search with Tavily
- Evidence-Grounded Answer (Hallucination nahi)
- Citations / Sources ke sath
- Confidence Score

## Kaise Chalayen?
1. API Keys sidebar me dalen (Gemini + Tavily)
2. Question likhen
3. Research Karo pe click karen

## Tech Used
- Python, Streamlit
- Google Gemini 1.5 Flash
- Tavily Search API
