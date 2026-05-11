from openai import OpenAI
from utils.prompts import prompt_sistema


def generar_guion(api_key, texto, formato, modo_fidelidad):

    client = OpenAI(api_key=api_key)

    prompt_usuario = f"""
FORMATO AUDIOVISUAL: {formato}

MODO FIDELIDAD ABSOLUTA: {modo_fidelidad}

TEXTO ORIGINAL:

{texto}
"""

    respuesta = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "system",
                "content": prompt_sistema
            },
            {
                "role": "user",
                "content": prompt_usuario
            }
        ],
        temperature=0
    )

    return respuesta.choices[0].message.content
