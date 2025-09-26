import os
from groq import Groq

# Initialisation du client Groq
client = Groq(api_key="GROQ_API_KEY")


# Filtre les questions pour ne répondre qu'à celles sur la musculation
def is_musculation_question(question):
    keywords = ["musculation", "fitness", "muscle", "force", "hypertrophie", "exercice", "salle de sport", "haltères",
                "barre", "protéine"]
    return any(keyword in question.lower() for keyword in keywords)


# Fonction principale du chatbot
def get_musculation_response(question):
    prompt = f"Réponds uniquement aux questions sur la musculation : {question}"

    try:
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama3-8b-8192",  # Modèle utilisé
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Une erreur s'est produite : {e}"
