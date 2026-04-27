"""Visualizar dados dos CSVs e banco de dados."""

import sqlite3
import pandas as pd
import os
from tabulate import tabulate


def show_csv_data(filename: str = "livros.csv", limit: int = 10):
    if not os.path.exists(filename):
        print(f"Arquivo '{filename}' não encontrado")
        return
    
    try:
        df = pd.read_csv(filename)
        print(f"\nDados do CSV - {filename} ({len(df)} registros)\n")
        
        display_df = df.head(limit).copy()
        display_df['preco'] = display_df['preco'].apply(lambda x: f"£{x:.2f}")
        
        print(tabulate(display_df, headers='keys', tablefmt='grid', showindex=True))
        
        if len(df) > limit:
            print(f"\n... e mais {len(df) - limit} registros")
        
    except Exception as e:
        print(f"Erro ao ler CSV: {e}")


def show_database_data(db_filename: str = "books.db", limit: int = 10):
    if not os.path.exists(db_filename):
        print(f"Arquivo '{db_filename}' não encontrado")
        return
    
    try:
        conn = sqlite3.connect(db_filename)
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM livros")
        total = cursor.fetchone()[0]
        
        cursor.execute(f"SELECT * FROM livros LIMIT {limit}")
        rows = cursor.fetchall()
        
        print(f"\nDados do banco - {db_filename} ({total} registros)\n")
                'Preço': f"£{row[2]:.2f}",
                'Status': row[3],
                'Avaliação': "★" * int(row[4]) + "☆" * (5 - int(row[4]))
            })
        
        print(tabulate(data, headers='keys', tablefmt='grid', showindex=False))
        
        if total > limit:
            print(f"\n... e mais {total - limit} registros")
        
        print("\n" + "="*100 + "\n")
        
        conn.close()
        
    except Exception as e:
        print(f"✗ Erro ao ler banco de dados: {e}")


def show_statistics(db_filename: str = "books.db") -> None:
    """
    Exibe estatísticas detalhadas do banco de dados.
    
    Args:
        db_filename: Nome do arquivo do banco de dados
    """
    if not os.path.exists(db_filename):
        print(f"✗ Arquivo '{db_filename}' não encontrado")
        return
    
    try:
        conn = sqlite3.connect(db_filename)
        cursor = conn.cursor()
        
        print("\n" + "="*100)
        print(f"📊 ESTATÍSTICAS DO BANCO DE DADOS")
        print("="*100 + "\n")
        
        # Total de livros
        cursor.execute("SELECT COUNT(*) FROM livros")
        total = cursor.fetchone()[0]
        print(f"Total de livros: {total}")
        
        # Preços
        cursor.execute("SELECT AVG(preco), MIN(preco), MAX(preco) FROM livros")
        avg_price, min_price, max_price = cursor.fetchone()
        print(f"\nPreços:")
        print(f"  • Média: £{avg_price:.2f}")
        print(f"  • Mínimo: £{min_price:.2f}")
        print(f"  • Máximo: £{max_price:.2f}")
        
        # Disponibilidade
        cursor.execute("SELECT disponibilidade, COUNT(*) FROM livros GROUP BY disponibilidade")
        availability = cursor.fetchall()
        print(f"\nDisponibilidade:")
        for status, count in availability:
            percentage = (count / total) * 100
            print(f"  • {status}: {count} ({percentage:.1f}%)")
        
        # Avaliações
        cursor.execute("SELECT AVG(avaliacao) FROM livros")
        avg_rating = cursor.fetchone()[0]
        print(f"\nAvaliações:")
        print(f"  • Média: {avg_rating:.2f}/5.0")
        
        # Distribuição de avaliações
        cursor.execute("SELECT avaliacao, COUNT(*) FROM livros GROUP BY avaliacao ORDER BY avaliacao")
        ratings = cursor.fetchall()
        print(f"  • Distribuição:")
        for rating, count in ratings:
            bar = "█" * int((count / total) * 50)
            print(f"    {int(rating)} ⭐: {bar} ({count})")
        
        # Top 5 mais caros
        cursor.execute("SELECT nome, preco FROM livros ORDER BY preco DESC LIMIT 5")
        top_expensive = cursor.fetchall()
        print(f"\nTop 5 Livros Mais Caros:")
        for i, (nome, preco) in enumerate(top_expensive, 1):
            print(f"  {i}. {nome[:50]}... - £{preco:.2f}")
        
        # Top 5 mais bem avaliados
        cursor.execute("SELECT nome, avaliacao FROM livros WHERE avaliacao > 0 ORDER BY avaliacao DESC LIMIT 5")
        top_rated = cursor.fetchall()
        print(f"\nTop 5 Livros Mais Bem Avaliados:")
        for i, (nome, rating) in enumerate(top_rated, 1):
            stars = "★" * int(rating) + "☆" * (5 - int(rating))
            print(f"  {i}. {nome[:50]}... - {stars} ({rating}/5.0)")
        
        print("\n" + "="*100 + "\n")
        
        conn.close()
        
    except Exception as e:
        print(f"✗ Erro ao gerar estatísticas: {e}")


def search_books(keyword: str, db_filename: str = "books.db") -> None:
    """
    Busca livros por palavra-chave.
    
    Args:
        keyword: Palavra-chave para busca
        db_filename: Nome do arquivo do banco de dados
    """
    if not os.path.exists(db_filename):
        print(f"✗ Arquivo '{db_filename}' não encontrado")
        return
    
    try:
        conn = sqlite3.connect(db_filename)
        cursor = conn.cursor()
        
        # Buscar livros com a palavra-chave no nome
        query = "SELECT id, nome, preco, disponibilidade, avaliacao FROM livros WHERE LOWER(nome) LIKE ?"
        cursor.execute(query, (f"%{keyword.lower()}%",))
        results = cursor.fetchall()
        
        print("\n" + "="*100)
        print(f"🔍 RESULTADOS DA BUSCA POR '{keyword}' ({len(results)} encontrados)")
        print("="*100 + "\n")
        
        if results:
            data = []
            for row in results:
                data.append({
                    'ID': row[0],
                    'Nome': row[1],
                    'Preço': f"£{row[2]:.2f}",
                    'Status': row[3],
                    'Avaliação': "★" * int(row[4]) + "☆" * (5 - int(row[4]))
                })
            
            print(tabulate(data, headers='keys', tablefmt='grid'))
        else:
            print("Nenhum livro encontrado com essa palavra-chave")
        
        print("\n" + "="*100 + "\n")
        
        conn.close()
        
    except Exception as e:
        print(f"✗ Erro ao buscar: {e}")


def main():
    """Menu interativo para visualizar dados."""
    
    print("\n" + "="*100)
    print("📚 VISUALIZADOR DE DADOS - BOOKS.TOSCRAPE.COM")
    print("="*100 + "\n")
    
    while True:
        print("\n[OPÇÕES]")
        print("1. Mostrar dados do CSV")
        print("2. Mostrar dados do banco de dados")
        print("3. Mostrar estatísticas")
        print("4. Buscar livro por palavra-chave")
        print("5. Sair")
        
        escolha = input("\nEscolha uma opção (1-5): ").strip()
        
        if escolha == "1":
            show_csv_data()
        elif escolha == "2":
            show_database_data()
        elif escolha == "3":
            show_statistics()
        elif escolha == "4":
            keyword = input("Digite a palavra-chave: ").strip()
            if keyword:
                search_books(keyword)
        elif escolha == "5":
            print("\n✓ Até logo!")
            break
        else:
            print("\n✗ Opção inválida!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrompido")
    except Exception as e:
        print(f"\n✗ Erro: {e}")
