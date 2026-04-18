import requests

# URL de submissão do formulário
url = "https://docs.google.com/forms/d/e/1FAIpQLSezejN36r3m9RLENlsztvDafuM4bpT1uvqmLEMid3CwlXvzrA/formResponse"


# Mapeamento das respostas com base nos Entry IDs identificados
data = {
    "entry.327406540": "Frontend?",                     # 1 - O que voce é?
    "entry.600589442": "Python",                       # 2 - Stack?     
  
}

def submit_and_response( ): # Função para enviar a request e retornar o status e o conteúdo da resposta
    try:
        print("Enviando requisição POST...")
        response = requests.post(url, data=data)
        
        print(f"\n--- Status da Resposta ---")
        print(f"Código HTTP: {response.status_code}") # 200 significa sucesso # 404 significa erro no client # 500 significa erro no servidor
        
        print(f"\n--- Conteúdo da Resposta (Primeiros 500 caracteres) ---")
        # Aqui o HTML que o Google retorna após o envio
        print(response.text[:500])
        
        if "Sua resposta foi registrada" in response.text or response.status_code == 200:
            print("\n✅ Sucesso: O servidor confirmou o recebimento!")
        else:
            print("\n❌ Erro: A resposta não contém a confirmação esperada.")
            
    except Exception as e:
        print(f"⚠️ Erro na execução: {e}")

if __name__ == "__main__":
    submit_and_response()