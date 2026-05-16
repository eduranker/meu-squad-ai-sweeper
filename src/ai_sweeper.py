import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

def tratar_dados_do_tabuleiro(tabuleiro_que_chegou):
    # Limpar os textos
    tabela = pd.DataFrame(tabuleiro_que_chegou)
    
    # Troca palavra por numeros
    tabela_limpa = tabela.replace({'Oculto': -1, 'Bandeira': -2}).astype(int)
    
    # Casos que pode aparecer
    casos_possiveis = [[-2], [-1], [0], [1], [2], [3], [4], [5], [6], [7], [8]]
    
    # Transforma em uma lista
    codificador = OneHotEncoder(sparse_output=False)
    codificador.fit(casos_possiveis)
    
    # Tabuleiro de 16x16 em uma coluna só de 256 casas
    lista_comprida = tabela_limpa.values.reshape(-1, 1)
    tabuleiro_traduzido = codificador.transform(lista_comprida)
    
    # RTabuleiro 16x16 com 11 categorias
    resultado_final = tabuleiro_traduzido.reshape(16, 16, 11)
    
    return resultado_final