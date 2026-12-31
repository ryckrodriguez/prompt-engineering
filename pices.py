import os
from pathlib import Path

from openai import OpenAI

# O Groq fala o mesmo protocolo da OpenAI: basta trocar a base_url
client = OpenAI(api_key=os.environ["GROQ_API_KEY"], base_url="https://api.groq.com/openai/v1")

arquivo = Path(__file__).with_name("pices.md")
prompt = arquivo.read_text(encoding="utf-8").split("## Resultados")[0].strip()

entradas = [
    "O sistema não gera minha nota fiscal desde ontem. Preciso disso urgente!",
    "Quando exporto o relatório em PDF no Safari, a tela trava.",
]

resultados = "## Resultados\n"
for entrada in entradas:
    for temperatura in (0.2, 0.9):
        resposta = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            temperature=temperatura,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": entrada},
            ],
        )
        resultados += f"\n### T={temperatura}: {entrada}\n\n{resposta.choices[0].message.content}\n"

arquivo.write_text(f"{prompt}\n\n{resultados}", encoding="utf-8")
print(resultados)
