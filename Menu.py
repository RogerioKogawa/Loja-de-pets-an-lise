# Menu.py
from analise_de_dados_service import AnaliseDadosService
from gerar_graficos import Graficos
from connection_factory import ConnectionFactory as cf

class Menu:
    @staticmethod
    def exibir_menu():
        print("\n--- Menu de Análises ---")
        print("1. Produtos mais vendidos")
        print("2. Receita total por tipo de produto")
        print("3. Comparativo de receita entre cachorro e gato")
        print("0. Sair")

    @staticmethod
    def iniciar():
        # A conexão é aberta uma única vez aqui
        connection = cf.get_connection()
        if not connection:
            print("Não foi possível conectar ao banco de dados. Encerrando.")
            return

        while True:
            Menu.exibir_menu()
            try:
                escolha = int(input("Escolha uma opção: "))
                if escolha == 1:
                    df = AnaliseDadosService.produtos_mais_vendidos(connection)
                    Graficos.plot_bar(
                        df=df,
                        x_col='tipo_produto',
                        y_col='quantidade',
                        title='Top 3 Produtos Mais Vendidos'
                    )
                elif escolha == 2:
                    df = AnaliseDadosService.receita_total_por_tipo(connection)
                    Graficos.plot_bar(
                        df=df,
                        x_col='tipo_produto',
                        y_col='receita_total',
                        title='Receita Total por Tipo de Produto'
                    )
                elif escolha == 3:
                    df = AnaliseDadosService.comparativo_animais(connection)
                    Graficos.plot_pie(
                        df=df,
                        labels_col='tipo_animal',
                        values_col='receita_total',
                        title='Comparativo de Receita entre Cachorro e Gato'
                    )

            except ValueError:
                print("Entrada inválida. Por favor, digite um número.")
            except Exception as e:
                print(f"Ocorreu um erro: {e}")
                break


