import pandas as pd
import matplotlib as mt


dados = {
    'Data': ['2024/08/01', '02/08/2024 ', '2024/08/04', '2024/08/05', '06/08/2024', '2024/08/07', 
             '2024/08/08', '2024/08/09', '10/08/2024', '2024/08/11', '2024/08/12', '13/08/2024', 
             '2024/08/14', '2024/08/15', '2024/01/03'],

    'Produto': ['Monitor Ultrawide','#####','Mouse Sem Fio','Notebook Pro',
                'Monitor Ultrawide','#####','Mouse Sem Fio','Mouse Sem Fio',
                '#####','Notebook Pro','Monitor Ultrawide','Notebook Pro',
                'Produto X','#####', '#####'],

    'Região':['Sudeste','NE','','Sul','Sudeste','NO','#####','Sul','Sul','#####',
              'Sudeste','NE','SUL','#####','Norte'], 

    'Quantidade_vendas': [5, '10', 25, 15, 3, 8, 12, 20, -5, 18, 4, 6,'1', 7, 10],

    'Valor_total_R$': [15000, '3000.00', 2.500, 750, 9000, 7992, '1', 1000, 250, 1800, 12000, '5994.00', '6000.00', 700, 1000],
    
    'Status_entrega': ['Entregue','','ENtregue','Cancelado','Entregue','Entregue',
                       'ENtregue','Cancelado','Entregue','','Entregue','Entregue','Entregue',
                       'Entregue','cancelado']
}

df_dados = pd.DataFrame(dados)

df_dados.to_csv("Banco_corrompido.csv")