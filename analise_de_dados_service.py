import pandas as pd

class AnaliseDadosService:

    @staticmethod
    def produtos_mais_vendidos(connection, top_n=3):
        """
        Retorna os top_n produtos mais vendidos.
        Colunas: tipo_produto, quantidade
        """
        df = pd.read_sql("SELECT tipo_produto FROM produtos;", connection)
        vc = df['tipo_produto'].value_counts().head(top_n).reset_index()
        vc.columns = ['tipo_produto', 'quantidade']
        return vc

    @staticmethod
    def receita_total_por_tipo(connection):
        """
        Retorna a receita total por tipo de produto.
        Colunas: tipo_produto, receita_total
        """
        df = pd.read_sql("SELECT tipo_produto, preco FROM produtos;", connection)
        receita_por_tipo = (
            df.groupby('tipo_produto')['preco']
              .sum()
              .reset_index()
              .rename(columns={'preco':'receita_total'})
              .sort_values(by='receita_total', ascending=False)
        )
        return receita_por_tipo

    @staticmethod
    def comparativo_animais(connection):
        """
        Retorna a receita total separando em Cachorro e Gato.
        Colunas: tipo_animal, receita_total
        """
        df = pd.read_sql("SELECT tipo_produto, preco FROM produtos;", connection)

        df['tipo_animal'] = df['tipo_produto'].apply(
            lambda x: 'Cachorro' if 'cachorro' in x.lower() else 'Gato'
        )

        receita = (
            df.groupby('tipo_animal')['preco']
              .sum()
              .reset_index()
              .rename(columns={'preco':'receita_total'})
        )
        return receita
