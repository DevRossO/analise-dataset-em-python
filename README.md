📊 Análise de Dados — Adult Income Dataset (Censo EUA 1994)

Este projeto realiza uma análise exploratória simples sobre dados do Censo dos Estados Unidos de 1994, permitindo ao usuário acessar informações sobre renda, escolaridade, ocupação e carga horária de trabalho de milhares de pessoas.
A aplicação é executada via terminal com um menu interativo.

🧾 Base de Dados

Nome: Adult Income Dataset (ou Census Income Dataset)
Origem: U.S. Census Bureau — Censo de 1994
Repositório: UCI Machine Learning Repository
Número de registros: ~32.561 linhas

✅Objetivo original da base: prever se uma pessoa ganha mais de US$ 50.000 por ano com base em atributos demográficos e ocupacionais.

Principais colunas:

Idade — idade da pessoa

Escolaridade — nível educacional

Ocupação — cargo/trabalho desempenhado

Sexo — Masculino ou Feminino

Renda — categorizada entre “Até 50 mil” e “Mais de 50 mil”

Horas por Semana — quantidade de horas trabalhadas semanalmente

entre outros atributos socioeconômicos.

⚡ Funcionalidades do Programa

Após carregar e traduzir parte dos dados, o programa disponibiliza um menu interativo no terminal, com as seguintes opções:

📈 Média de renda por nível de escolaridade
Calcula e exibe a renda média com base na escolaridade (ex.: Ensino Médio, Graduação, Mestrado…).

👷 10 ocupações mais comuns
Lista as ocupações com maior frequência no dataset.

⏳ Média de horas trabalhadas por semana (homens e mulheres)
Mostra a média de carga horária semanal separada por sexo.

🔎 Pesquisar pessoas por 2 atributos
Permite filtrar registros com base em sexo e renda (ex.: “Feminino” + “Mais de 50 mil”).

🔀 Analisar interseção e diferença entre grupos

Interseção: pessoas que ganham mais de 50 mil e trabalham mais de 40h/semana.

Diferença: pessoas que trabalham mais de 40h/semana, mas não ganham mais de 50 mil.

🚪 Sair

🛠️ Tecnologias Utilizadas

Python 3

Pandas
 — manipulação e análise de dados

Biblioteca padrão (csv, collections)

📂 Estrutura do Projeto
📁 projeto-censo/
├── adult.csv                # Arquivo original da base de dados
├── adult_traduzido.csv      # Arquivo gerado com valores traduzidos
├── censo.py                 # Código principal com menu interativo
├── README.md                # Documentação do projeto

🚀 Como Executar

Certifique-se de ter o Python 3 instalado.

Instale o pandas, se necessário:

pip install pandas


Coloque o arquivo adult.csv na mesma pasta do projeto.

Execute o script:

python censo.py


Escolha a funcionalidade desejada no menu.

🧠 Observações

A base original está em inglês. Algumas colunas e valores foram traduzidos para português para facilitar a interação.

Algumas funções exibem parcialmente os dados no terminal (por padrão, o Pandas limita a exibição de linhas).

É possível exportar ou adaptar os resultados conforme a necessidade.

📚 Referências

UCI Machine Learning Repository – Adult Dataset

U.S. Census Bureau, 1994 — Public Use Microdata Sample.