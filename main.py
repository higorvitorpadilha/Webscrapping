"""
Script principal para coletar e armazenar dados de livros do site books.toscrape.com.
Salva os dados em CSV e SQLite.
"""

import os
import pandas as pd
from datetime import datetime
from scraper import scrape_books
from database import setup_database


def save_to_csv(books: list, filename: str = "livros.csv") -> bool:
    try:
        df = pd.DataFrame(books)
        df.to_csv(filename, index=False, encoding='utf-8')
        print(f"Salvo em {filename} - {len(books)} livros")
        return True
    except Exception as e:
        print(f"Erro ao salvar: {e}")
        return False


def display_statistics(books: list) -> None:
    if not books:
        print("Nenhum livro coletado")
        return
    
    df = pd.DataFrame(books)
    
    print(f"\n--- Estatísticas ---")
    print(f"Total: {len(books)} livros")
    print(f"Preço médio: £{df['preco'].mean():.2f}")
    print(f"Preço min/max: £{df['preco'].min():.2f} / £{df['preco'].max():.2f}")
    
    in_stock = (df['disponibilidade'] == 'In stock').sum()
    print(f"Em estoque: {in_stock}")
    
    print(f"Avaliação média: {df['avaliacao'].mean():.2f}/5")
    print()


def main():
    print("\nIniciando scraping...\n")
    
    csv_filename = "livros.csv"
    db_filename = "books.db"
    
    books = scrape_books(delay=0.5)
    
    if not books:
        print("Erro: nenhum livro coletado. Verifica sua conexão.")
        return
    
    save_to_csv(books, csv_filename)
    
    db = setup_database(db_filename)
    inserted_count = db.insert_many(books)
    total_in_db = db.get_count()
    
    print(f"{inserted_count} livros salvos")
    print(f"Total no banco: {total_in_db}")
    
    display_statistics(books)
    
    print("\nConcluído!")
    print(f"CSV: {csv_filename}")
    print(f"Banco: {db_filename}")
    
    db.close()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrompido")
    except Exception as e:
        print(f"Erro: {e}")
