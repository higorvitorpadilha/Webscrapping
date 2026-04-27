"""Análise avançada dos dados."""

import sqlite3
import pandas as pd
import os
from datetime import datetime


def gerar_relatorio_texto(db_filename: str = "books.db", output_file: str = None):
    if not os.path.exists(db_filename):
        print(f"Arquivo '{db_filename}' não encontrado")
        return
    
    try:
        conn = sqlite3.connect(db_filename)
        df = pd.read_sql_query("SELECT * FROM livros", conn)
        
        relatorio = []
        relatorio.append("=" * 100)
        relatorio.append("RELATÓRIO - BOOKS.TOSCRAPE.COM")
        relatorio.append(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        relatorio.append("=" * 100)
        
        # Resumo
        relatorio.append("\n1. RESUMO")
        relatorio.append("-" * 100)
        relatorio.append(f"Total: {len(df)} livros")
        
        # Preços
        relatorio.append("\n2. PREÇOS")
        relatorio.append("-" * 100)
        relatorio.append(f"Média: £{df['preco'].mean():.2f}")
        relatorio.append(f"Min: £{df['preco'].min():.2f}")
        relatorio.append(f"Max: £{df['preco'].max():.2f}")
        relatorio.append(f"Total: £{df['preco'].sum():.2f}")
        
        # Top 10 mais caros
        relatorio.append("\nTop 10 Mais Caros:")
        top_10 = df.nlargest(10, 'preco')[['nome', 'preco', 'disponibilidade']]
        for i, (_, row) in enumerate(top_10.iterrows(), 1):
            status = "Em estoque" if row['disponibilidade'] == 'In stock' else "Fora"
            relatorio.append(f"  {i}. £{row['preco']:.2f} - {row['nome'][:60]} ({status})")
        
        # Disponibilidade
        relatorio.append("\n3. DISPONIBILIDADE")
        relatorio.append("-" * 100)
        availability = df['disponibilidade'].value_counts()
        for status, count in availability.items():
            percentage = (count / len(df)) * 100
            relatorio.append(f"{status}: {count} ({percentage:.1f}%)")
        
        # Avaliações
        relatorio.append("\n4. AVALIAÇÕES")
        relatorio.append("-" * 100)
        relatorio.append(f"Média: {df['avaliacao'].mean():.2f}/5.0")
        relatorio.append(f"Min: {df['avaliacao'].min():.2f}/5.0")
        relatorio.append(f"Max: {df['avaliacao'].max():.2f}/5.0")
        
        relatorio.append("\nDistribuição:")
        rating_dist = df['avaliacao'].value_counts().sort_index()
        for rating in [5.0, 4.0, 3.5, 3.0, 2.5, 2.0, 1.0]:
            count = rating_dist.get(rating, 0)
            percentage = (count / len(df)) * 100
            bar = "█" * int((count / len(df)) * 40)
            relatorio.append(f"  {rating}/5: {bar} {count} ({percentage:.1f}%)")
        
        # Top 10 mais bem avaliados
        relatorio.append("\nTop 10 Livros Mais Bem Avaliados:")
        top_rated = df.nlargest(10, 'avaliacao')[['nome', 'avaliacao', 'preco']].drop_duplicates(subset=['nome'])
        for i, (_, row) in enumerate(top_rated.iterrows(), 1):
            stars = "★" * int(row['avaliacao']) + "☆" * (5 - int(row['avaliacao']))
            relatorio.append(f"  {i:2d}. {stars} {row['avaliacao']}/5.0 - {row['nome'][:50]} (£{row['preco']:.2f})")
        
        # Seção 5: Análise Combinada
        relatorio.append("\n5. ANÁLISE COMBINADA")
        relatorio.append("-" * 100)
        
        # Melhores custo-benefício (baratos e bem avaliados)
        relatorio.append("\nMelhores custo-benefício (Preço até £30 e avaliação >= 3.0):")
        good_value = df[(df['preco'] <= 30) & (df['avaliacao'] >= 3.0)].nlargest(5, 'avaliacao')
        for i, (_, row) in enumerate(good_value.iterrows(), 1):
            stars = "★" * int(row['avaliacao']) + "☆" * (5 - int(row['avaliacao']))
            relatorio.append(f"  {i}. £{row['preco']:6.2f} {stars} - {row['nome'][:50]}")
        
        if len(good_value) == 0:
            relatorio.append("  Nenhum livro encontrado com esses critérios")
        
        # Livros mais caros mas bem avaliados
        relatorio.append("\nLivros Premium (Mais caros E bem avaliados - acima da média):")
        avg_price = df['preco'].mean()
        premium = df[(df['preco'] > avg_price) & (df['avaliacao'] >= df['avaliacao'].mean())].nlargest(5, 'preco')
        for i, (_, row) in enumerate(premium.iterrows(), 1):
            stars = "★" * int(row['avaliacao']) + "☆" * (5 - int(row['avaliacao']))
            relatorio.append(f"  {i}. £{row['preco']:6.2f} {stars} - {row['nome'][:50]}")
        
        if len(premium) == 0:
            relatorio.append("  Nenhum livro encontrado com esses critérios")
        
        # Seção 6: Estatísticas Finais
        relatorio.append("\n6. ESTATÍSTICAS FINAIS")
        relatorio.append("-" * 100)
        total_in_stock_value = df[df['disponibilidade'] == 'In stock']['preco'].sum()
        relatorio.append(f"Valor total dos livros em estoque: £{total_in_stock_value:.2f}")
        relatorio.append(f"Valor médio por livro: £{df['preco'].mean():.2f}")
        relatorio.append(f"Mediana de preço: £{df['preco'].median():.2f}")
        
        # Juntar relatório
        conteudo = "\n".join(relatorio)
        conteudo += "\n\n" + "=" * 100 + "\n"
        
        # Exibir e salvar
        print("\n" + conteudo)
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(conteudo)
            print(f"✓ Relatório salvo em '{output_file}'")
        
        conn.close()
        
    except Exception as e:
        print(f"✗ Erro ao gerar relatório: {e}")


def exportar_para_excel(db_filename: str = "books.db", output_file: str = "livros.xlsx") -> None:
    """
    Exporta dados para arquivo Excel com múltiplas abas.
    
    Args:
        db_filename: Nome do arquivo do banco de dados
        output_file: Nome do arquivo Excel de saída
    """
    try:
        conn = sqlite3.connect(db_filename)
        df = pd.read_sql_query("SELECT * FROM livros", conn)
        
        # Criar writer para Excel
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            # Aba 1: Todos os livros
            df.to_excel(writer, sheet_name='Todos os Livros', index=False)
            
            # Aba 2: Livros em estoque
            in_stock = df[df['disponibilidade'] == 'In stock']
            in_stock.to_excel(writer, sheet_name='Em Estoque', index=False)
            
            # Aba 3: Análise de preços
            preco_stats = pd.DataFrame({
                'Métrica': ['Média', 'Mediana', 'Mínimo', 'Máximo', 'Desvio Padrão'],
                'Valor (£)': [
                    df['preco'].mean(),
                    df['preco'].median(),
                    df['preco'].min(),
                    df['preco'].max(),
                    df['preco'].std()
                ]
            })
            preco_stats.to_excel(writer, sheet_name='Análise de Preços', index=False)
            
            # Aba 4: Top 20 mais caros
            top_20 = df.nlargest(20, 'preco')
            top_20.to_excel(writer, sheet_name='Top 20 Mais Caros', index=False)
            
            # Aba 5: Distribuição de avaliações
            rating_dist = df['avaliacao'].value_counts().sort_index(ascending=False)
            rating_df = pd.DataFrame({
                'Avaliação': rating_dist.index,
                'Quantidade': rating_dist.values,
                'Percentual (%)': (rating_dist.values / len(df) * 100).round(2)
            })
            rating_df.to_excel(writer, sheet_name='Distribuição de Avaliações', index=False)
        
        print(f"✓ Arquivo Excel '{output_file}' criado com sucesso")
        conn.close()
        
    except ImportError:
        print("✗ O módulo 'openpyxl' não está instalado. Instale com:")
        print("   pip install openpyxl")
    except Exception as e:
        print(f"✗ Erro ao exportar para Excel: {e}")


def main():
    """Menu para análise avançada."""
    
    print("\n" + "="*100)
    print("📊 ANÁLISE AVANÇADA - BOOKS.TOSCRAPE.COM")
    print("="*100 + "\n")
    
    print("[OPÇÕES]")
    print("1. Gerar relatório de texto")
    print("2. Salvar relatório em arquivo")
    print("3. Exportar para Excel")
    print("4. Sair")
    
    escolha = input("\nEscolha uma opção (1-4): ").strip()
    
    try:
        if escolha == "1":
            gerar_relatorio_texto()
        elif escolha == "2":
            nome_arquivo = input("Nome do arquivo (padrão: relatorio.txt): ").strip()
            if not nome_arquivo:
                nome_arquivo = "relatorio.txt"
            gerar_relatorio_texto(output_file=nome_arquivo)
        elif escolha == "3":
            nome_arquivo = input("Nome do arquivo (padrão: livros.xlsx): ").strip()
            if not nome_arquivo:
                nome_arquivo = "livros.xlsx"
            exportar_para_excel(output_file=nome_arquivo)
        elif escolha == "4":
            print("\n✓ Até logo!")
        else:
            print("\n✗ Opção inválida!")
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrompido")
    except Exception as e:
        print(f"\n✗ Erro: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
