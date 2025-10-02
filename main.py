import requests

api_url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

try:
    response = requests.get(api_url)
    data = response.json()
    dollar_exchange_rate = float(data["USDBRL"]["bid"])

    real_amount = float(input("Digite o valor em Reais (R$)  para converter: "))

    dollar_amount = real_amount / dollar_exchange_rate

    print(f"R${real_amount} é equivalante a ${dollar_amount:.2f}")
except requests.exceptions.RequestException:
    print(
        "Erro: Não foi possível conectar à API de cotação. Verifique sua conexão com a internet."
    )

except ValueError:
    print(
        "Erro: O valor digitado não é um número válido. Por favor, digite apenas números."
    )

except KeyError:
    print("Erro: A cotação da moeda não foi encontrada na resposta da API.")
