"""Validação do projeto."""

import sys
import subprocess
import os


def verificar_python():
    print("\n[1/6] Python...")
    print(f"  Versão: {sys.version}")
    print(f"  Executável: {sys.executable}")
    return True


def verificar_modulos():
    print("\n[2/6] Módulos...")
    
    modulos = {
        'requests': 'HTTP requests',
        'bs4': 'BeautifulSoup4',
        'pandas': 'Pandas',
        'sqlite3': 'SQLite3'
    }
    
    todos_ok = True
    
    for modulo, nome in modulos.items():
        try:
            __import__(modulo)
            print(f"  OK: {nome}")
        except ImportError:
            print(f"  FALTA: {nome}")
            todos_ok = False
    
    return todos_ok


def verificar_arquivos():
    print("\n[3/6] Arquivos...")
    
    arquivos = [
        'main.py', 'scraper.py', 'database.py',
        'view_data.py', 'exemplos.py', 'config.py',
        'requirements.txt', 'README.md', 'QUICKSTART.txt'
    ]
    
    todos_ok = True
    
    for arquivo in arquivos:
        if os.path.exists(arquivo):
            tamanho = os.path.getsize(arquivo)
            print(f"  OK: {arquivo} ({tamanho} bytes)")
        else:
            print(f"  FALTA: {arquivo}")
            todos_ok = False
    
    return todos_ok


def verificar_conectividade():
    print("\n[4/6] Conectividade...")
    
    try:
        import requests
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.head("http://books.toscrape.com/", headers=headers, timeout=5)
        
        if response.status_code == 200:
            print(f"  ✓ Conectado ao site (status {response.status_code})")
            return True
        else:
            print(f"  ⚠️  Site retornou status {response.status_code}")
            return True  # Não é falha crítica
            
    except Exception as e:
        print(f"  ⚠️  Não foi possível conectar: {e}")
        print(f"     (Verifique sua conexão com a internet)")
        return True  # Não é falha crítica


def verificar_banco_dados():
    """Verifica se consegue criar e usar o banco de dados."""
    print("\n[5/6] Verificando banco de dados...")
    
    try:
        import sqlite3
        
        # Tentar criar banco de teste
        conn = sqlite3.connect(':memory:')
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE teste (
                id INTEGER PRIMARY KEY,
                nome TEXT NOT NULL
            )
        """)
        
        cursor.execute("INSERT INTO teste (nome) VALUES (?)", ("teste",))
        cursor.execute("SELECT * FROM teste")
        result = cursor.fetchone()
        
        conn.close()
        
        if result:
            print(f"  ✓ Banco de dados funcionando corretamente")
            return True
        else:
            print(f"  ✗ Erro ao testar banco de dados")
            return False
            
    except Exception as e:
        print(f"  ✗ Erro ao testar banco de dados: {e}")
        return False


def verificar_permissoes():
    """Verifica se tem permissão para criar arquivos."""
    print("\n[6/6] Verificando permissões...")
    
    try:
        # Tentar criar arquivo de teste
        test_file = "._test_write_permission.tmp"
        
        with open(test_file, 'w') as f:
            f.write("teste")
        
        if os.path.exists(test_file):
            os.remove(test_file)
            print(f"  ✓ Permissão de escrita OK")
            return True
        else:
            print(f"  ✗ Não foi possível criar arquivo")
            return False
            
    except Exception as e:
        print(f"  ✗ Erro de permissão: {e}")
        return False


def main():
    """Executa todas as verificações."""
    
    print("\n" + "="*70)
    print("🔍 VALIDAÇÃO DO PROJETO - WEB SCRAPING")
    print("="*70)
    
    resultados = []
    
    # Executar verificações
    resultados.append(("Python", verificar_python()))
    resultados.append(("Módulos", verificar_modulos()))
    resultados.append(("Arquivos", verificar_arquivos()))
    resultados.append(("Conectividade", verificar_conectividade()))
    resultados.append(("Banco de Dados", verificar_banco_dados()))
    resultados.append(("Permissões", verificar_permissoes()))
    
    # Resumo
    print("\n" + "="*70)
    print("📊 RESUMO")
    print("="*70 + "\n")
    
    todos_ok = True
    
    for nome, resultado in resultados:
        status = "✓" if resultado else "✗"
        print(f"{status} {nome}")
        if not resultado:
            todos_ok = False
    
    print("\n" + "="*70)
    
    if todos_ok:
        print("\n✅ TUDO OK! Você pode começar a usar o projeto:")
        print("\n   1. Instalar dependências:")
        print("      python setup.py")
        print("\n   2. Executar o scraping:")
        print("      python main.py")
        print("\n   3. Visualizar dados:")
        print("      python view_data.py")
        print("\n")
    else:
        print("\n⚠️  ALGUNS PROBLEMAS FORAM ENCONTRADOS")
        print("\nPossíveis soluções:")
        print("  • Instale as dependências: pip install -r requirements.txt")
        print("  • Verifique sua conexão com a internet")
        print("  • Certifique-se de ter permissão de escrita nesta pasta")
        print("\n")
    
    print("="*70 + "\n")
    
    return todos_ok


if __name__ == "__main__":
    sucesso = main()
    sys.exit(0 if sucesso else 1)
