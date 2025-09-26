import pandas as pd

# Carregar arquivos
df1 = pd.read_csv("Fornecedores.csv")
df2 = pd.read_csv("Transportadoras.csv")
df3 = pd.read_csv("Vendas Globais.csv") 
df4 = pd.read_csv("Vendedores.csv")

print("\n")
print("Quem são os meus 10 maiores clientes, em termos de vendas ($)?")

# -------- Primeira query: somar vendas por cliente e pegar os 10 maiores --------
clientes = (
    df3.groupby(["ClienteID", "ClienteNome"])["Vendas"]  
    .sum()
    .sort_values(ascending=False)        
    .head(10)                           
    .reset_index()                       
)

clientes["Vendas"] = clientes["Vendas"].round(2)
print(clientes)


print("\n")
print("Quais os três maiores países, em termos de vendas ($)?")
print("\n")

# Agrupar por país e somar vendas
top_paises = (
    df3.groupby("ClientePaísID")["Vendas"]
    .sum()
    .sort_values(ascending=False)
    .head(3)
    .reset_index()
)   

# Formatar vendas com 2 casas decimais
top_paises["Vendas"] = top_paises["Vendas"].round(2)

print(top_paises)


print("\n")
print("Quais as categorias de produtos que geram maior faturamento (vendas $) no Brasil?")
print("\n")


vendas_brasil = df3[df3["ClientePaísID"] == "BRA"]

# Agrupar por categoria e somar vendas
categorias_brasil = (
    vendas_brasil.groupby("CategoriaNome")["Vendas"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

# Formatar vendas com 2 casas decimais
categorias_brasil["Vendas"] = categorias_brasil["Vendas"].round(2)

print(categorias_brasil)



print("\n")
print("Qual a despesa com frete envolvendo cada transportadora?")
print("\n")


frete_por_transp = (
    df3.groupby("TransportadoraID")["Frete"]
    .sum()
    .reset_index()
)

# Juntar com a tabela de transportadoras para pegar o nome
frete_por_transp = frete_por_transp.merge(
    df2[["TransportadoraID", "TransportadoraNome"]],
    left_on="TransportadoraID",
    right_on="TransportadoraID",
    how="left"
)

# Formatar valores com 2 casas decimais
frete_por_transp["Frete"] = frete_por_transp["Frete"].round(2)

# Mostrar resultado com nome da transportadora e valor total do frete
print(frete_por_transp[["TransportadoraNome", "Frete"]])

print("\n")
print("Quais são os principais clientes (vendas $) do segmento “Calçados Masculinos” (Men ́s Footwear) na Alemanha?")
print("\n")

filtro2 = (df3["CategoriaNome"] == "Men´s Footwear") & (df3["ClientePaísID"] == "DEU")
vendas_filtradas = df3[filtro2]

# Agrupar por cliente e somar vendas
top_clientes = (
    vendas_filtradas.groupby("ClienteNome")["Vendas"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

# Formatar vendas com 2 casas decimais
top_clientes["Vendas"] = top_clientes["Vendas"].round(2)

print(top_clientes)


print("\n")
print("Quais os vendedores que mais dão descontos nos Estados Unidos?")
print("\n")


vendas_eua = df3[df3["ClientePaísID"] == "USA"]

# Agrupar por vendedor somando os descontos
descontos_vendedores = (
    vendas_eua.groupby("VendedorID")["Desconto"]
    .sum()
    .reset_index()
)

# Merge para pegar o nome do vendedor
descontos_vendedores = descontos_vendedores.merge(
    df4[["VendedorID", "VendedorNome"]],
    on="VendedorID",
    how="left"
)

# Ordenar do maior desconto para o menor
descontos_vendedores = descontos_vendedores.sort_values(by="Desconto", ascending=False)

# Arredondar valores
descontos_vendedores["Desconto"] = descontos_vendedores["Desconto"].round(2)

# Mostrar resultado
print(descontos_vendedores[["VendedorNome", "Desconto"]])


print("\n")
print("Quais os fornecedores que dão a maior margem de lucro ($) no segmento de “Vestuário Feminino” (Womens wear)?")
print("\n")


# Filtrar apenas vendas do segmento "Womens wear"
vendas_feminino = df3[df3["CategoriaNome"] == "Womens wear"]

# Agrupar por fornecedor somando margem bruta
margem_fornecedores = (
    vendas_feminino.groupby("FornecedorID")["Margem Bruta"]
    .sum()
    .reset_index()
)

# Merge para pegar o nome do fornecedor
margem_fornecedores = margem_fornecedores.merge(
    df1[["FornecedorID", "FornecedorNome"]],
    on="FornecedorID",
    how="left"
)

# Ordenar do maior para o menor
margem_fornecedores = margem_fornecedores.sort_values(by="Margem Bruta", ascending=False)

# Arredondar valores
margem_fornecedores["Margem Bruta"] = margem_fornecedores["Margem Bruta"].round(2)

# Mostrar resultado final
print(margem_fornecedores[["FornecedorNome", "Margem Bruta"]])


print("\n")
print("Quanto que foi vendido ($) no ano de 2009? Analisando as vendas anuais entre 2009 e 2012, podemos concluir que o faturamento vem crescendo, se mantendo estável ou decaindo?")
print("\n")


df3["Data"] = pd.to_datetime(df3["Data"], errors="coerce", format="%d/%m/%Y")

# Filtrar apenas o ano de 2009
vendas_2009 = df3[df3["Data"].dt.year == 2009]["Vendas"].sum()

print(f"Vendas em 2009: R$ {vendas_2009:,.2f}")

# --- Para analisar 2009 a 2012 ---
vendas_anos = (
    df3[(df3["Data"].dt.year >= 2009) & (df3["Data"].dt.year <= 2012)]
    .groupby(df3["Data"].dt.year)["Vendas"]
    .sum()
    .reset_index()
)

vendas_anos["Vendas"] = vendas_anos["Vendas"].round(2)
print("\nFaturamento anual 2009-2012:")
print(vendas_anos)


print("\n")
print("Quais são os principais clientes (vendas $) do segmento 'Calçados Masculinos' (CategoriaID=6) no ano de 2013? Para quais cidades houve venda e quanto?")
print("\n")

# Filtrar por CategoriaID=6 e Ano=2013
filtro_2013 = (df3["CategoriaID"] == 6) & (df3["Data"].dt.year == 2013)
vendas_2013 = df3[filtro_2013]

if vendas_2013.empty:
    print("Não houve vendas em 2013 no segmento de Calçados Masculinos (CategoriaID=6).")
else:
    # Principais clientes em 2013
    clientes_2013 = (
        vendas_2013.groupby(["ClienteID", "ClienteNome"])["Vendas"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    clientes_2013["Vendas"] = clientes_2013["Vendas"].round(2)

    print("Principais clientes em 2013:")
    print(clientes_2013)

    print("\nVendas por cidade em 2013:")
    # Agrupar por cidade
    cidades_2013 = (
        vendas_2013.groupby("ClienteCidade")["Vendas"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    cidades_2013["Vendas"] = cidades_2013["Vendas"].round(2)

    print(cidades_2013)


print("\nVendas na Europa por país ($):\n")

# Lista de países europeus presentes na sua base
paises_europa = [
    "France", "Ireland", "UK", "Germany", "Sweden", "Belgium",
    "Spain", "Portugal", "Austria", "Switzerland", "Finland",
    "Italy", "Poland", "Denmark", "Norway"
]

# Filtrar apenas vendas na Europa
vendas_europa = df3[df3["ClientePaís"].isin(paises_europa)]

if vendas_europa.empty:
    print("Não há registros de vendas para os países europeus na base.")
else:
    # Agrupar por país e somar vendas
    vendas_por_pais = (
        vendas_europa.groupby("ClientePaís")["Vendas"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    vendas_por_pais["Vendas"] = vendas_por_pais["Vendas"].round(2)

    # Ajustar índice para começar em 1
    vendas_por_pais.index = range(1, len(vendas_por_pais)+1)

    print(vendas_por_pais)


