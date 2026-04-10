import pandas as pd
import random


def amostragem_aleatoria_simples(df, n_registros):
    return df.sample(n=n_registros, random_state=1)


def amostragem_sistematica(df, n_registros):
    tamanho_populacao = len(df)
    passo = tamanho_populacao // n_registros

    random.seed(1)
    inicio = random.randint(0, passo)

    indices = []
    indice_atual = inicio

    for i in range(n_registros):
        if indice_atual < tamanho_populacao:
            indices.append(indice_atual)
        indice_atual = indice_atual + passo

    amostra = df.iloc[indices]
    return amostra


def amostragem_por_grupos(df, n_registros, n_grupos=10):
    random.seed(1)

    grupos = []
    tamanho_grupo = len(df) // n_grupos

    grupo_atual = 0
    contador = 0

    for i in range(len(df)):
        grupos.append(grupo_atual)
        contador = contador + 1
        if contador >= tamanho_grupo and grupo_atual < n_grupos - 1:
            grupo_atual = grupo_atual + 1
            contador = 0

    df_temp = df.copy()
    df_temp["grupo"] = grupos

    grupos_disponiveis = list(range(n_grupos))
    random.shuffle(grupos_disponiveis)

    amostra = pd.DataFrame()

    for g in grupos_disponiveis:
        filtro = df_temp["grupo"] == g
        dados_do_grupo = df_temp[filtro]

        amostra = pd.concat([amostra, dados_do_grupo])

        if len(amostra) >= n_registros:
            break

    amostra_final = amostra.head(n_registros)
    amostra_final = amostra_final.drop(columns=["grupo"])

    return amostra_final


def main():
    caminho_csv = "data/credit_data.csv"

    df = pd.read_csv(caminho_csv)

    df.dropna(subset=["age", "income", "loan"], inplace=True)

    n_amostra = 1000

    print("Total de registros:", len(df))
    print("Tamanho de amostras a pegar:", n_amostra)
    print()

    amostra_simples = amostragem_aleatoria_simples(df, 1000)
    amostra_sistematica = amostragem_sistematica(df, 1000)
    amostra_grupos = amostragem_por_grupos(df, 1000)

    media_age_real = df["age"].mean()
    media_income_real = df["income"].mean()
    media_loan_real = df["loan"].mean()

    media_age_simples = amostra_simples["age"].mean()
    media_income_simples = amostra_simples["income"].mean()
    media_loan_simples = amostra_simples["loan"].mean()

    media_age_sistematica = amostra_sistematica["age"].mean()
    media_income_sistematica = amostra_sistematica["income"].mean()
    media_loan_sistematica = amostra_sistematica["loan"].mean()

    media_age_grupos = amostra_grupos["age"].mean()
    media_income_grupos = amostra_grupos["income"].mean()
    media_loan_grupos = amostra_grupos["loan"].mean()

    print("=== População Completa (Real) ===")
    print("Age:", round(media_age_real, 2))
    print("Income:", round(media_income_real, 2))
    print("Loan:", round(media_loan_real, 2))
    print()

    print("=== Amostragem Simples ===")
    print("Age:", round(media_age_simples, 2))
    print("Income:", round(media_income_simples, 2))
    print("Loan:", round(media_loan_simples, 2))
    print()

    print("=== Amostragem Sistemática ===")
    print("Age:", round(media_age_sistematica, 2))
    print("Income:", round(media_income_sistematica, 2))
    print("Loan:", round(media_loan_sistematica, 2))
    print()

    print("=== Amostragem por Grupos ===")
    print("Age:", round(media_age_grupos, 2))
    print("Income:", round(media_income_grupos, 2))
    print("Loan:", round(media_loan_grupos, 2))
    print()


if __name__ == "__main__":
    main()
