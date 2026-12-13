"""Assistant conversationnel local avec Ollama et Streamlit."""

import streamlit as st

from config import DEFAULT_MODEL, DEFAULT_TEMPERATURE, SYSTEM_PROMPT
from llm import OllamaError, chat_stream, list_models
from utils.history import (
    add_message,
    export_txt,
    new_history,
    set_system_prompt,
    visible_messages,
)

st.set_page_config(page_title="Assistant LLM local", page_icon="🤖")
st.title("🤖 Assistant conversationnel (Ollama)")

# --- État de la session ---
if "history" not in st.session_state:
    st.session_state.history = new_history(SYSTEM_PROMPT)

# --- Barre latérale ---
with st.sidebar:
    st.header("Paramètres")

    try:
        models = list_models()
    except OllamaError as e:
        models = []
        st.error(str(e))
    if not models:
        models = [DEFAULT_MODEL]
        st.warning("Aucun modèle détecté. Lance : ollama pull llama3.2")

    index = 0
    for i, name in enumerate(models):
        if name.startswith(DEFAULT_MODEL):
            index = i
            break
    model = st.selectbox("Modèle LLM", models, index=index)

    temperature = st.slider("Température", 0.0, 1.5, DEFAULT_TEMPERATURE, 0.1)

    system_prompt = st.text_area("Prompt système", SYSTEM_PROMPT, height=130)
    set_system_prompt(st.session_state.history, system_prompt)

    if st.button("🗑️ Nouvelle conversation", use_container_width=True):
        st.session_state.history = new_history(system_prompt)
        st.rerun()

    if visible_messages(st.session_state.history):
        st.download_button(
            "💾 Exporter en TXT",
            data=export_txt(st.session_state.history, model),
            file_name="conversation.txt",
            mime="text/plain",
            use_container_width=True,
        )

# --- Affichage de l'historique ---
for msg in visible_messages(st.session_state.history):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- Saisie d'une nouvelle question ---
question = st.chat_input("Pose ta question...")
if question:
    add_message(st.session_state.history, "user", question)
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            answer = st.write_stream(
                chat_stream(model, st.session_state.history, temperature)
            )
            add_message(st.session_state.history, "assistant", answer)
        except OllamaError as e:
            st.error(str(e))
            st.session_state.history.pop()  # retire la question sans réponse
