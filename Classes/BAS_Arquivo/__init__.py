import os

def ExisteArquivo(caminho_nomeArquivo):
    return os.path.exists(caminho_nomeArquivo)

def AbreArquivo (caminho_nomeArquivo):
    if not ExisteArquivo(caminho_nomeArquivo):
        print('O arquivo não foi localizado em ' + caminho_nomeArquivo + '.')
        return False

    try:
        arq = open(caminho_nomeArquivo)
    except Exception as erro:
        print(f'Ocorreu o erro {erro}.' + ' ao tentar abrir o arquivo em ' + caminho_nomeArquivo + '.')
        return False

    return arq

def CriaArquivo (caminho_nomeArquivo):
    if ExisteArquivo(caminho_nomeArquivo):
        print('O arquivo já existe em ' + caminho_nomeArquivo + '.')
        return False

    try:
        arq = open(caminho_nomeArquivo, 'w')
    except Exception as erro:
        print(f'Ocorreu o erro {erro}.' + ' ao tentar abrir o arquivo em ' + caminho_nomeArquivo + '.')
        return False

    return arq

def RegistraLinhaArquivo (arquivo, texto, pularLinha):
    try:
        if pularLinha:
            arquivo.write(texto + '\n')
        else:
            arquivo.write(texto)
    except Exception as erro:
        print(f'Ocorreu o erro {erro}.' + ' ao tentar registrar um texto no arquivo informado.')
        return False

    return True


