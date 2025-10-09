import pandas as pd
import matplotlib as mt


dados = {
    'Data': ['2024/08/01', 'XXXX/XX/XX ', '2024/08/04', '2024/08/05', 'XXXX/XX/XX', 'Errorrrrr',
             '2024/08/08', '2024/08/09', 'XXXX/XX/XX', '2024/08/11', 'Errorrrrrr', '13/08/2024',
             '-', '2024/08/15', '-',
             '-', '17/08/2024', 'Errorrrrrrr', '2024/07/19', '20/08/2024',
             '2024/08/21', 'XXXX/XX/XX', '2024/08/23', 'XXXX/XX/XX', '2024/08/25'],

    'Produto': ['Monitor Ultrawide','#####','&&&&&&','Notebook Pro',
                'Monitor Ultrawide','#####','&&&&&&','&&&&&&',
                '#####','Notebook Pro','Monitor Ultrawide','Notebook Pro',
                'Errorrrrrrr','#####', '#####',
                'Notebook Pro','Monitor Ultrawide','Errorrrrrrr','#####','&&&&&&',
                'Monitor Ultrawide','NaN','Notebook Pro','#####','Nan'],

    'Região':['Sudeste','NE','','&&','Sudeste','NO','#####','&&','&&','Sudeste',
              'Sudeste','NE','SUL','#####','Norte',
              '','SUL','Sudeste','#####','Norte',
              'NE','NO','Sudeste','&&','SUL'],

    'Quantidade_vendas': [5, '10', 'Errorrrrrr', '&', 3, '#', '&', 'zero', -5, "sddg", "ajsjd", 6,'1', 7, 10,
                          15, '8', 'Errorrrrrrr', '-2', 'zero',
                          '#', 'zero', 9, '&', 'abc'],

    'Valor_total_R$': [15000, '3000.00', 2.500, 750, 9000, 7992, '1', 'NaN', 250, 1800, 12000, '5994.00', '6000.00', 700, 1000,
                       '12500', 4.500, 800, 450, '150.00',
                       'NaN', 1000, '3596.00', 900, 'sete mil'],

    'Status_entrega': ['Entregue','','ENtregue','Cancelado','Entregue','-',
                       '-','Cancelado','-','','','','',
                       'Entregue','cancelado',
                       'ENTREGUE','Cancelado','','XX','ENtregue',
                       'XX','Entregue','','XX','Entregue']
}


df_dados = pd.DataFrame(dados)
print(df_dados)

df_dados.to_csv("Banco_corrompido_final.csv", index=False, sep=',', decimal='.')
