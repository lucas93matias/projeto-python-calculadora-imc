# --- Função para calcular o IMC ---
def calcular_imc(peso, altura):
    """
    Calcula o Índice de Massa Corpórea (IMC).
    Fórmula: IMC = peso / (altura * altura)
    """
    # Verifica se a altura é zero para evitar divisão por zero
    if altura == 0:
        return None # Retorna 'None' (nulo) se a altura for zero

    imc = peso / (altura * altura)
    return imc

# --- Função para classificar o IMC ---
def classificar_imc(imc):
    """
    Retorna a classificação de saúde baseada no valor do IMC.
    """
    if imc is None:
        return "Não foi possível calcular (altura inválida)."
    elif imc < 18.5:
        return f"Seu IMC é {imc:.2f} (Magreza)"
    elif imc < 24.9:
        return f"Seu IMC é {imc:.2f} (Normal)"
    elif imc < 29.9:
        return f"Seu IMC é {imc:.2f} (Sobrepeso)"
    elif imc < 39.9:
        return f"Seu IMC é {imc:.2f} (Obesidade)"
    else:
        return f"Seu IMC é {imc:.2f} (Obesidade Grave)"

# --- Função Principal (main) para rodar o programa ---
def main():
    """
    Função principal que pede os dados ao usuário e mostra o resultado.
    """
    print("--- Calculadora de IMC (Índice de Massa Corpórea) ---")
    
    try:
        # Pede o peso ao usuário e converte para float (número decimal)
        # Usamos .replace() para permitir que o usuário digite ',' ou '.'
        peso_str = input("Digite seu peso (em kg, ex: 70.5): ").replace(',', '.')
        peso = float(peso_str)

        # Pede a altura ao usuário
        altura_str = input("Digite sua altura (em metros, ex: 1.75): ").replace(',', '.')
        altura = float(altura_str)

        # 1. Calcula o IMC
        imc = calcular_imc(peso, altura)
        
        # 2. Classifica o IMC
        classificacao = classificar_imc(imc)
        
        # 3. Mostra o resultado
        print("\n--- RESULTADO ---")
        print(classificacao)

    except ValueError:
        # Se o usuário digitar um texto (ex: "oitenta quilos") em vez de um número
        print("\n[ERRO] Você digitou um valor inválido. Por favor, use apenas números.")
    except Exception as e:
        # Pega qualquer outro erro inesperado
        print(f"\n[ERRO] Ocorreu um problema: {e}")

# --- Ponto de entrada do script ---
# Verifica se este arquivo está sendo rodado diretamente (e não importado)
if __name__ == "__main__":
    main() # Executa a função principal