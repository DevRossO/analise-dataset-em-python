import pandas as pd

df = pd.read_csv("adult.csv")

df.rename(columns={
    'age': 'Idade',
    'workclass': 'Classe de Trabalho',
    'fnlwgt': 'Peso Amostral',
    'education': 'Escolaridade',
    'education-num': 'Anos de Estudo',
    'marital-status': 'Estado Civil',
    'occupation': 'Ocupação',
    'relationship': 'Relação Familiar',
    'race': 'Raça',
    'sex': 'Sexo',
    'capital-gain': 'Ganho de Capital',
    'capital-loss': 'Perda de Capital',
    'hours-per-week': 'Horas por Semana',
    'native-country': 'País de Origem',
    'income': 'Renda'
}, inplace=True)

df['Ocupação'] = df['Ocupação'].replace({
    'Prof-specialty': 'Profissional especializado',
    'Craft-repair': 'Artesão / Reparador',
    'Exec-managerial': 'Executivo / Gerente',
    'Adm-clerical': 'Administrativo / Escriturário',
    'Sales': 'Vendas',
    'Other-service': 'Outros serviços',
    'Machine-op-inspct': 'Operador de máquina / Inspetor',
    '?': 'Não informado',
    'Transport-moving': 'Transporte / Motorista',
    'Handlers-cleaners': 'Auxiliar / Limpeza'
})  

df['Sexo'] = df['Sexo'].replace({'Male':'Masculino','Female':'Feminino'})
df['Escolaridade'] = df['Escolaridade'].replace({
    'HS-grad':'Ensino Médio completo',
    'Bachelors':'Graduação',
    'Masters':'Mestrado',
})
df['Renda'] = df['Renda'].replace({'<=50K':'Até 50 mil','>50K':'Mais de 50 mil'})

df.to_csv("adult_traduzido.csv", index=False)

def media_renda_por_escolaridade(df):

    valores_renda = {'Mais de 50 mil': 60000, 'Até 50 mil': 40000}
    df['Renda_valor'] = df['Renda'].map(valores_renda)

    media_por_escolaridade = df.groupby('Escolaridade')['Renda_valor'].mean()

    print("Média de renda por nível de escolaridade:")
    for escolaridade, media in media_por_escolaridade.items():
        print(f"{escolaridade}: R$ {media:.2f}")

def ocupacoes_comuns(df):

    ocupacoes_comuns = df['Ocupação'].value_counts().head(10)
    print("\n10 ocupações mais comuns:")
    for ocupacao, contagem in ocupacoes_comuns.items():
        print(f"{ocupacao}: {contagem}")

def media_horas_trabalhadas(df):

    media_horas = df.groupby('Sexo')['hours.per.week'].mean()
    print("\nMédia de horas trabalhadas por semana entre homens e mulheres:")
    for sexo, media in media_horas.items():
        print(f"{sexo}: {media:.2f} horas")

def pesquisar_por_atributos(df):
    atributo1 = input("Sexo (Masculino/Feminino): ").strip().capitalize()
    atributo2 = input("Renda (Até 50 mil/Mais de 50 mil): ").strip().lower()

    if "até" in atributo2:
        atributo2 = "Até 50 mil"
    elif "mais" in atributo2:
        atributo2 = "Mais de 50 mil"

    filtro = df[(df['Sexo'] == atributo1) & (df['Renda'] == atributo2)]

    if not filtro.empty:
        print(f"\nPessoas do sexo {atributo1} com renda {atributo2}:")
        print(filtro)
    else:
        print(f"\nNenhuma pessoa encontrada com sexo {atributo1} e renda {atributo2}.")

def analisar_interseccao_diferenca(df):

    grupo_a = df[df['Renda'] == 'Mais de 50 mil']
    grupo_b = df[df['hours.per.week'] > 40]

    interseccao = pd.merge(grupo_a, grupo_b, how='inner')
    diferenca = grupo_b[~grupo_b.index.isin(interseccao.index)]

    print(f"\nInterseção (pessoas que ganham mais de 50k e trabalham mais de 40 horas por semana): {len(interseccao)} pessoas")
    print(interseccao)

    print(f"\nDiferença (pessoas que trabalham mais de 40 horas por semana mas não ganham mais de 50k): {len(diferenca)} pessoas")
    print(diferenca)

def menu():
    while True:
        print("\nEscolha uma funcionalidade:")
        print("1 - Média de renda por nível de escolaridade")
        print("2 - 10 ocupações mais comuns")
        print("3 - Média de horas trabalhadas por semana entre homens e mulheres")
        print("4 - Pesquisar pessoas por 2 atributos")
        print("5 - Analisar interseção e diferença entre grupos")
        print("0 - Sair")

        escolha = input("Digite o número da funcionalidade desejada: ")

        if escolha == '1':
            media_renda_por_escolaridade(df)
        elif escolha == '2':
            ocupacoes_comuns(df)
        elif escolha == '3':
            media_horas_trabalhadas(df)
        elif escolha == '4':
            pesquisar_por_atributos(df)
        elif escolha == '5':
            analisar_interseccao_diferenca(df)
        elif escolha == '0':
            break
        else:
            print("Opção inválida")

menu()