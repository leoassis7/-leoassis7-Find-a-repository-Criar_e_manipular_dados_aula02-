import pandas as pd


df_vendas = pd.read_excel('./aula02/vendas_roupas.xlsx')
print(df_vendas)
print(df_vendas.head(10))

# descobrir quantas unidades foram vendidas no período, 
# calcular a média de preços dos produtos,
# identificar o maior valor e o menor valor de faturamento, 
# expor os produtos que receberam avaliações baixas dos clientes e 
# exibir apenas os produtos com faturamento acima da média

print('\n\nTotal de Unidades Vendidas')
print(f'Total: {df_vendas['Unidades Vendidas'].sum()}')

print('\n\nMédia de Preços dos Produtos')
print(f'Média de Preço R$: {df_vendas['Preco por Unidade (R$)'].mean()}')

print('\n\nMaior Faturamento Total')
print(f'Maior Faturamento R$: {df_vendas['Faturamento Total (R$)'].max()}')

print('\n\nMenor Faturamento Total')
print(f'Menor Faturamento R$: {df_vendas['Faturamento Total (R$)'].min()}')

print('\n\nProdutos c/ Avaliação Baixa')
print(df_vendas[df_vendas['Satisfacao'] == "BAIXO"])

print('\n\nMédia de Faturamento Total')
print(f'Média de Faturamento Total R$: {df_vendas['Faturamento Total (R$)'].mean()}')

media = df_vendas['Faturamento Total (R$)'].mean()

print('\n\nProdutos c/ Faturamento acima da média')
print(df_vendas[df_vendas['Faturamento Total (R$)'] > media])
