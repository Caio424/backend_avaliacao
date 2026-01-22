from typing import Dict

RULES = {
    "Financeiro/Vendas": {
        "keywords": ["preço", "comprar", "custo", "valor", "dinheiro"],
        "solucao_tecnica": "Verificar tabela de preços e encaminhar ao vendas.",
        "solucao_cliente": "Um consultor enviará uma proposta em breve."
    },
    "Suporte Técnico": {
        "keywords": ["erro", "falha", "ajuda", "bug", "problema"],
        "solucao_tecnica": "Verificar logs (Splunk) e abrir ticket Jira.",
        "solucao_cliente": "Nossa equipe técnica já está analisando o problema."
    },
    "Saudação": {
        "keywords": ["olá", "bom dia", "boa tarde"],
        "solucao_tecnica": "Responder cordialmente.",
        "solucao_cliente": "Olá! Como podemos ajudar?"
    }
}

def predict_category(text: str) -> Dict:
    text_lower = text.lower()
    for category, data in RULES.items():
        if any(k in text_lower for k in data["keywords"]):
            return {
                "categoria": category,
                "explicacao": f"Termos detectados: {', '.join([k for k in data['keywords'] if k in text_lower])}",
                "solucao_cliente": data["solucao_cliente"],
                "solucao_tecnica": data["solucao_tecnica"],
                "confianca": "alta"
            }
    return {
        "categoria": "Outros",
        "explicacao": "Nenhuma palavra-chave específica encontrada.",
        "solucao_cliente": "Um atendente irá analisar sua mensagem.",
        "solucao_tecnica": "Triagem manual necessária.",
        "confianca": "baixa"
    }
