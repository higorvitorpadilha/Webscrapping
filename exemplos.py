"""Exemplos de como usar os módulos."""

from scraper import BookScraper, scrape_books
from database import BookDatabase, setup_database
import pandas as pd


def exemplo_1_scraping_basico():
    print("\n--- Exemplo 1: Scraping Básico ---\n")
    
    books = scrape_books(delay=0.5)
    
    print(f"Primeiros 3 livros:\n")
    for i, book in enumerate(books[:3], 1):
        print(f"{i}. {book['nome']}")
        print(f"   Preço: £{book['preco']}")
        print(f"   Disponível: {book['disponibilidade']}")
        print(f"   Avaliação: {book['avaliacao']}/5\n")


def exemplo_2_scraping_customizado():
    print("\n--- Exemplo 2: Scraping Customizado ---\n")
    
    scraper = BookScraper(delay=1.0)
    
    try:
        books = scraper.scrape_all_books()
        
        in_stock = [b for b in books if b['disponibilidade'] == 'In stock']
        
        print(f"Total: {len(books)}")
        print(f"Em estoque: {len(in_stock)}")
        print(f"Fora de estoque: {len(books) - len(in_stock)}")
        
    finally:
        scraper.close()


def exemplo_3_banco_dados():
    print("\n--- Exemplo 3: Banco de Dados ---\n")
    
    db = setup_database("exemplo_books.db")
    
    try:
        books = [
            {
                'nome': 'Harry Potter',
                'preco': 55.48,
                'disponibilidade': 'In stock',
                'avaliacao': 4.0
            },
            {
                'nome': 'Tango with Django',
                'preco': 23.37,
                'disponibilidade': 'Out of stock',
                'avaliacao': 3.5
            }
        ]
        
        count = db.insert_many(books)
        print(f"\n✓ {count} livros inseridos")
        
        # Recuperar todos os livros
        all_books = db.get_all_books()
        print(f"✓ Total de livros no banco: {db.get_count()}")
        
        # Mostrar livros
        print("\nLivros no banco:")
        for book in all_books:
            print(f"  • {book['nome']}: £{book['preco']}")
    
    finally:
        db.close()


def exemplo_4_pandas():
    """Exemplo 4: Análise com Pandas."""
    print("\n" + "="*60)
    print("EXEMPLO 4: Análise com Pandas")
    print("="*60 + "\n")
    
    # Fazer scraping
    books = scrape_books(delay=0.5)
    
    # Converter para DataFrame
    df = pd.DataFrame(books)
    
    # Análises
    print(f"\nTotal de livros: {len(df)}")
    print(f"Preço médio: £{df['preco'].mean():.2f}")
    print(f"Avaliação média: {df['avaliacao'].mean():.2f}")
    
    # Livros mais caros
    print(f"\nTop 3 livros mais caros:")
    top_3 = df.nlargest(3, 'preco')[['nome', 'preco']]
    for idx, (_, row) in enumerate(top_3.iterrows(), 1):
        print(f"  {idx}. {row['nome']}: £{row['preco']:.2f}")
    
    # Contar por disponibilidade
    print(f"\nDisponiblidade:")
    print(df['disponibilidade'].value_counts())


def exemplo_5_pipeline_completo():
    """Exemplo 5: Pipeline completo (scraping + database + CSV)."""
    print("\n" + "="*60)
    print("EXEMPLO 5: Pipeline Completo")
    print("="*60 + "\n")
    
    # 1. Fazer scraping
    print("Step 1: Fazendo scraping...")
    books = scrape_books(delay=0.5)
    print(f"✓ {len(books)} livros coletados\n")
    
    # 2. Salvar em CSV
    print("Step 2: Salvando em CSV...")
    df = pd.DataFrame(books)
    df.to_csv("exemplo_livros.csv", index=False)
    print("✓ Arquivo 'exemplo_livros.csv' criado\n")
    
    # 3. Salvar em banco de dados
    print("Step 3: Salvando em banco de dados...")
    db = setup_database("exemplo_pipeline.db")
    count = db.insert_many(books)
    print(f"✓ {count} livros inseridos\n")
    
    # 4. Análises
    print("Step 4: Análises...")
    print(f"Total: {len(books)} livros")
    print(f"Preço médio: £{df['preco'].mean():.2f}")
    print(f"Avaliação média: {df['avaliacao'].mean():.2f}")
    
    db.close()


def main():
    """Menu para escolher qual exemplo executar."""
    
    print("\n" + "="*60)
    print("📚 EXEMPLOS DE USO - WEB SCRAPING")
    print("="*60 + "\n")
    
    print("[EXEMPLOS DISPONÍVEIS]")
    print("1. Scraping Básico")
    print("2. Scraping Customizado")
    print("3. Banco de Dados")
    print("4. Análise com Pandas")
    print("5. Pipeline Completo")
    print("6. Executar Todos")
    print("7. Sair")
    
    escolha = input("\nEscolha uma opção (1-7): ").strip()
    
    try:
        if escolha == "1":
            exemplo_1_scraping_basico()
        elif escolha == "2":
            exemplo_2_scraping_customizado()
        elif escolha == "3":
            exemplo_3_banco_dados()
        elif escolha == "4":
            exemplo_4_pandas()
        elif escolha == "5":
            exemplo_5_pipeline_completo()
        elif escolha == "6":
            exemplo_1_scraping_basico()
            exemplo_3_banco_dados()
            exemplo_4_pandas()
        elif escolha == "7":
            print("\n✓ Até logo!")
        else:
            print("\n✗ Opção inválida!")
    
    except Exception as e:
        print(f"\n✗ Erro: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
