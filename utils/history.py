"""Gestion de l'historique de la conversation."""

from datetime import datetime


def new_history(system_prompt):
    """Crée une nouvelle conversation avec le prompt système."""
    return [{"role": "system", "content": system_prompt}]


def add_message(history, role, content):
    """Ajoute un message (user ou assistant) à l'historique."""
    history.append({"role": role, "content": content})


def set_system_prompt(history, system_prompt):
    """Met à jour le prompt système (premier message)."""
    if history and history[0]["role"] == "system":
        history[0]["content"] = system_prompt
    else:
        history.insert(0, {"role": "system", "content": system_prompt})


def visible_messages(history):
    """Messages à afficher (sans le prompt système)."""
    return [m for m in history if m["role"] != "system"]


def export_txt(history, model):
    """Exporte la conversation au format texte."""
    lines = [
        f"Conversation du {datetime.now():%d/%m/%Y %H:%M}",
        f"Modèle : {model}",
        "=" * 40,
        "",
    ]
    for m in visible_messages(history):
        who = "Utilisateur" if m["role"] == "user" else "Assistant"
        lines.append(f"[{who}]")
        lines.append(m["content"])
        lines.append("")
    return "\n".join(lines)
