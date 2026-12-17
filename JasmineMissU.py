from cryptography.fernet import Fernet
import os

def carregar_chave():
    return open("chave.key", "rb").read()

def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "Jasmine.py" or nome != "JasmineMissU.py" or not nome.endswith(".key"):
                lista.append(caminho)
    return lista

def descriptografar_arquivo(arquivo, chave):
    with open(arquivo, "rb") as file:
        f = Fernet(chave)
        dados = file.read()
        try:
            dados_desemcriptados = f.decrypt(dados)
        except:
            print("Chave incorreta")
    with open(arquivo, "wb") as file:
        file.write(dados_desemcriptados)

def mensagem_desemcriptada():
    with open("Jasmine Never Gonna Give You Up.txt ", "w") as f:
        f.write("Seus dados foram descriptografados isso não significa \n")
        f.write("Que a Jasmine não possa voltar até porque.... \n")
        f.write("Jasmine never gonna give you up never gonna let you down... \n")
        f.write("Jasmine never gonna round around and desert you, never gonna make you cry, never gonna say good bye, never gonna tell a lie and hurt you.... \n")

def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    mensagem_desemcriptada
    print("And If you ask me how I'm feeling, don't tell me are to blind to see, never gonna give you up, never gonna let you down, never gonna round around and desert you, never gonna make you cry, never gonna say goodbye never gonna tell a lie and hurt you...")    

if __name__=="__main__":
    main()
    