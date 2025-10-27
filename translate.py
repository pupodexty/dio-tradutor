import requests
from bs4 import BeautifulSoup
import openai

AZURE_OPENAI_ENDPOINT = "https://meu-recurso-exemplo.openai.azure.com/"
AZURE_OPENAI_KEY = "1234567890abcdef1234567890abcdef"
DEPLOYMENT_NAME = "gpt-dio-translate"

# Configuração do OpenAI
openai.api_type = "azure"
openai.api_key = AZURE_OPENAI_KEY
openai.api_base = AZURE_OPENAI_ENDPOINT
openai.api_version = "2023-07-01-preview"

def get_text_from_url(url):
    """Extrai o texto principal de uma URL."""
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    for script in soup(["script", "style"]):
        script.decompose()
    text = soup.get_text(separator=" ", strip=True)
    return text

def translate_text(text, target_language="English"):
    """Usa Azure OpenAI para traduzir texto."""
    prompt = f"Traduza o seguinte texto para {target_language}:\n\n{text}"
    response = openai.ChatCompletion.create(
        engine=DEPLOYMENT_NAME,
        messages=[
            {"role": "system", "content": "Você é um tradutor profissional."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=2000
    )
    return response.choices[0].message["content"]

if __name__ == "__main__":
    url = input("Digite a URL para tradução: ")
    text = get_text_from_url(url)
    translated = translate_text(text, target_language="English")
    print("\n--- Texto Traduzido ---\n")
    print(translated)
