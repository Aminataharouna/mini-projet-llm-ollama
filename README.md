# 🤖 Assistant conversationnel intelligent (LLM local avec Ollama)

Mini-projet individuel : un assistant conversationnel qui utilise un modèle de langage
exécuté **localement** avec Ollama, avec une interface web faite avec Streamlit.

**Auteur :** _à compléter (prénom et nom)_

## Fonctionnalités

- Conversation avec un LLM local via l'API HTTP d'Ollama
- Historique des échanges affiché sous forme de conversation
- Nouvelle conversation (réinitialisation)
- Choix du modèle LLM dans la barre latérale
- Prompt système modifiable
- Gestion des erreurs (Ollama éteint, délai dépassé, etc.)
- Bonus : affichage progressif (streaming), réglage de la température, export de la conversation en TXT

## Technologies

Python 3 · Ollama · Streamlit · Requests · Git/GitHub

## Structure du projet

```
mini-projet-llm-ollama/
├── app.py            # Interface Streamlit
├── llm.py            # Communication avec Ollama (API HTTP)
├── config.py         # Paramètres (URL, modèle, prompt système)
├── requirements.txt
├── README.md
├── .gitignore
├── utils/
│   ├── __init__.py
│   └── history.py    # Gestion de l'historique
└── screenshots/
    └── interface.png
```

## Installation

1. Installer [Ollama](https://ollama.com/download) puis télécharger un modèle :

   ```
   ollama pull llama3.2
   ```

2. Cloner le dépôt :

   ```
   git clone https://github.com/VOTRE-NOM/mini-projet-llm-ollama.git
   cd mini-projet-llm-ollama
   ```

3. Créer un environnement virtuel et installer les dépendances :

   ```
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # Mac / Linux
   pip install -r requirements.txt
   ```

## Exécution

Vérifier qu'Ollama est lancé, puis :

```
streamlit run app.py
```

L'application s'ouvre sur http://localhost:8501.

## Captures d'écran

![Interface](screenshots/interface.png)

## Modèle LLM utilisé : Llama 3.2

- **Développeur :** Meta
- **Version utilisée :** llama3.2 (3 milliards de paramètres)
- **Quantification :** Q4_K_M (modèle compressé, environ 2 Go)
- **Longueur de contexte :** jusqu'à 128 000 tokens
- **Langues :** multilingue (dont le français)
- **Pourquoi ce choix :** modèle léger, rapide sur un PC ordinaire, bon en français.

> À vérifier et compléter avec la sortie de la commande `ollama show llama3.2`.

## Principe de fonctionnement

1. L'utilisateur écrit une question dans l'interface Streamlit.
2. `app.py` ajoute la question à l'historique (`utils/history.py`).
3. `llm.py` envoie tout l'historique à Ollama (`POST /api/chat`).
4. La réponse arrive progressivement (streaming) et s'affiche dans la conversation.
5. La réponse est ajoutée à l'historique, ce qui permet au modèle de suivre le contexte.
