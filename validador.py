# Passo 1: Importar a biblioteca Pandas
# Pandas é a nossa ferramenta principal para ler e manipular os dados do arquivo CSV.
import pandas as pd

# Passo 2: Ler o arquivo CSV
# Usamos a função read_csv para carregar os dados do nosso arquivo para uma estrutura chamada DataFrame.
# Um DataFrame é como uma tabela ou planilha dentro do Python.
try:
    df = pd.read_csv('analise_qualidade.csv')
except FileNotFoundError:
    print("Erro: O arquivo 'analise_qualidade.csv' não foi encontrado.")
    print("Certifique-se de que o script e o arquivo CSV estão na mesma pasta.")
    exit()

# Passo 3: Criar a coluna "resultado" com base na comparação
# Para cada linha da nossa tabela, comparamos as duas colunas de finalização.
# Se forem iguais, o resultado é "Correto". Se forem diferentes, é "Revertido".
def verificar_resultado(linha):
    if linha['finalizacao_analista'] == linha['finalizacao_final']:
        return 'Correto'
    else:
        return 'Revertido'

# A função 'apply' executa nossa função 'verificar_resultado' para cada linha do DataFrame.
# O resultado é armazenado na nova coluna 'resultado'.
df['resultado'] = df.apply(verificar_resultado, axis=1)

# Passo 4: Calcular os totais
# Contamos quantas vezes cada valor ('Correto', 'Revertido') aparece na coluna 'resultado'.
contagem_resultados = df['resultado'].value_counts()

# Pegamos os valores da contagem. Usamos .get(chave, 0) para evitar erros caso não haja nenhum 'Revertido' ou 'Correto'.
decisoes_corretas = contagem_resultados.get('Correto', 0)
decisoes_revertidas = contagem_resultados.get('Revertido', 0)

# O total de pedidos é simplesmente o número total de linhas no nosso DataFrame.
total_pedidos = len(df)

# Passo 5: Calcular a taxa de acerto
# A fórmula é (corretas / total) * 100. Verificamos se total_pedidos não é zero para evitar divisão por zero.
if total_pedidos > 0:
    taxa_acerto = (decisoes_corretas / total_pedidos) * 100
else:
    taxa_acerto = 0.0

# Passo 6: Imprimir o resumo final
# Usamos f-strings (as strings com um 'f' no início) para formatar e exibir nosso relatório de forma clara.
print("\n--- Relatório de Qualidade da Análise ---")
print(f"Total de Pedidos Analisados: {total_pedidos}")
print(f"Decisões Corretas: {decisoes_corretas}")
print(f"Decisões Revertidas: {decisoes_revertidas}")
print(f"Taxa de Acerto: {taxa_acerto:.1f}%") # :.1f formata o número para ter apenas uma casa decimal
print("----------------------------------------\n")