# Importa o módulo que permite trabalhar com arquivos .ini
import configparser

# Importa o módulo para usar comandos do sistema operacional
import os

# Limpa a tela do terminal (funciona no Windows)
os.system("cls")

# Nome do arquivo .ini
# Usar caminho relativo é ideal para projetos no GitHub
ARQUIVO_INI = 'exercico_c.ini'

# Cria o objeto ConfigParser
# Ele será responsável por ler, modificar e salvar o arquivo .ini
configb = configparser.ConfigParser()

# Lê o arquivo .ini e carrega os dados para a memória
configb.read(ARQUIVO_INI, encoding='utf-8')


# ===== SOLICITA NOVOS DADOS AO USUÁRIO =====
novo_nome = input("Novo nome: ").strip().lower()
nova_idade = input("Nova idade: ").strip()

# Atualiza os valores da seção [usuario_b] na memória
configb['usuario_c']['nome'] = novo_nome
configb['usuario_c']['idade'] = nova_idade

# Limpa a tela novamente
os.system("cls")

# ===== SALVA AS ALTERAÇÕES NO ARQUIVO .ini =====
# O with garante que o arquivo será fechado corretamente
with open(ARQUIVO_INI, 'w', encoding='utf-8') as arquivo_c:
    # Escreve no arquivo tudo que está no configparser
    configb.write(arquivo_c)

# Mensagem final para o usuário
print("* Informações atualizadas com sucesso *")
