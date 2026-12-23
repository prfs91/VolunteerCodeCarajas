"""Prepara e inicia o projeto no Linux, no Windows e no macOS.

Linux e macOS: python3 iniciar.py
Windows:       python iniciar.py

Pode ser executado quantas vezes quiser: o que já existe não é apagado.
"""
import os
import secrets
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
VENV = RAIZ / '.venv'
PYTHON = VENV / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')


def rodar(*argumentos):
    subprocess.run([str(PYTHON), *argumentos], cwd=RAIZ, check=True)


def criar_ambiente():
    if not PYTHON.exists():
        print('1/4 Criando o ambiente virtual...')
        try:
            subprocess.run([sys.executable, '-m', 'venv', str(VENV)], check=True)
        except subprocess.CalledProcessError:
            sys.exit('Não foi possível criar o ambiente. No Ubuntu, Debian ou Mint, rode:\n'
                     '  sudo apt install python3-venv\ne tente de novo.')
    print('2/4 Instalando as dependências...')
    rodar('-m', 'pip', 'install', '--quiet', '--disable-pip-version-check', '-r', 'requirements-dev.txt')


def criar_env():
    destino = RAIZ / '.env'
    if destino.exists():
        print('3/4 O .env já existe e foi mantido.')
        return
    print('3/4 Criando o .env com senhas aleatórias...')
    texto = (RAIZ / '.env.example').read_text(encoding='utf-8')
    texto = texto.replace('SECRET_KEY=\n', f'SECRET_KEY={secrets.token_urlsafe(50)}\n')
    texto = texto.replace('DB_PASSWORD=\n', f'DB_PASSWORD={secrets.token_hex(24)}\n')
    destino.write_text(texto, encoding='utf-8')
    destino.chmod(0o600)  # No Linux e no macOS, só o dono do arquivo consegue ler


def main():
    if sys.version_info < (3, 11):
        sys.exit('Instale o Python 3.11 ou mais novo.')
    criar_ambiente()
    criar_env()
    print('4/4 Preparando o banco de dados...')
    rodar('manage.py', 'migrate')
    print('\nPronto! Abra http://127.0.0.1:8000 e use Ctrl+C para parar.')
    print('Primeira vez? Pare e crie seu usuário com o comando createsuperuser do guia.\n')
    rodar('manage.py', 'runserver')


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nSistema parado.')
    except subprocess.CalledProcessError as erro:
        sys.exit(f'\nO comando falhou (código {erro.returncode}). A mensagem acima mostra o motivo.')
