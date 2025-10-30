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
                'Monitor Ultrawide','NaN','Notebook Pro','#####','NaN'],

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

df_dados['Valor_total_R$'] =    (
    df_dados['Valor_total_R$']
    .astype(str)
    .replace('1', 2000)
    .replace('12500', 12500)
    .replace('3596.00', 3596.00)
    .replace('150.00', 150.00)
    .replace('1', 2000)
    .replace('6000.00', 6000.00)
    .replace('sete mil', 7000)
    .replace('NaN', 3444)
    .astype(float)
)


#-------------------------------------------------------#


#Corrigir a coluna Quantidade_vendas
df_dados['Quantidade_vendas']  =  (

    df_dados['Quantidade_vendas']
    .astype(str) 
    .replace('', '10')
    .replace('-5', '5') 
    .replace('&', '5')
    .replace('sddg', '3')
    .replace('ajsjd', '9')
    .replace('zero', '0')
    .replace('abc', '7')
    .replace('#', '0') 
    .replace('-2', '2')
    .replace('Errorrrrrrr', 4)
    .replace('Errorrrrrr', 25)
    .astype(int)
)



#----------------------------------------------------------#

#Corrigir a coluna Status_entrega
df_dados['Status_entrega'] = (
    df_dados['Status_entrega']
    .str.strip()
    .replace('', 'Pendente')
    .replace('-', 'Entregue')
    .replace('XX','Cancelado')
    .str.lower()
    .str.capitalize()
)

#----------------------------------------------------------#

#Corrigir a coluna Região
df_dados['Região'] = (
    df_dados["Região"]
    .replace("#####", "Centro Oeste")
    .replace("", "Sul")
    .replace("NE", "Rio Grande do Norte")
    .replace("NO", "Nordeste")
    .replace('&&', "Sul")
    .str.lower()
    .str.capitalize()
)

#----------------------------------------------------------#

#Corrigir a coluna Produto
df_dados['Produto'] = (
    df_dados['Produto']
    .replace('#####', "Monitor")
    .replace('&&&&&&', 'Mouse Gamer')
    .replace('NaN', "Roteador")
    .replace('Errorrrrrrr', 'Cabo de Rede')

)

#----------------------------------------------------------#

#Corrigir a coluna Data
df_dados['Data'] = (
    df_dados['Data']
    .replace('-', '2024/01/03')
    .replace('XXXX/XX/XX', '2024/03/03')
    .replace('XXXX/XX/XX ', '2024/06/06')
    .replace('Errorrrrrrr', '2024/05/09')
    .replace('Errorrrrrr', '2024/02/01')
    .replace('Errorrrrr', '2024/09/09')
)


print(df_dados)



df_dados.to_csv("Banco_corrigido_final.csv", index=False, sep=',', decimal='.')
