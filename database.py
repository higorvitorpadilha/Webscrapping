"""Gerenciador do banco de dados SQLite."""

import sqlite3
from typing import List, Dict


class BookDatabase:
    def __init__(self, db_name: str = "books.db"):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
    
    def create_connection(self):
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.cursor = self.conn.cursor()
        except sqlite3.Error as e:
            print(f"Erro ao conectar: {e}")
            raise
    
    def create_table(self):
        if self.cursor is None:
            self.create_connection()
        
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE,
            preco REAL NOT NULL,
            disponibilidade TEXT NOT NULL,
            avaliacao REAL NOT NULL,
            data_coleta TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        
        try:
            self.cursor.execute(create_table_sql)
            self.conn.commit()
        except sqlite3.Error as e:
            print(f"Erro ao criar tabela: {e}")
            raise
    
    def insert_many(self, books: List[Dict]) -> int:
        if self.cursor is None:
            self.create_connection()
        
        inserted_count = 0
        insert_sql = """
        INSERT INTO livros (nome, preco, disponibilidade, avaliacao)
        VALUES (?, ?, ?, ?)
        """
        
        for book in books:
            try:
                self.cursor.execute(
                    insert_sql,
                    (book['nome'], book['preco'], book['disponibilidade'], book['avaliacao'])
                )
                inserted_count += 1
            except sqlite3.IntegrityError:
                pass
            except sqlite3.Error as e:
                print(f"Erro: {e}")
        
        self.conn.commit()
        return inserted_count
    
    def get_all_books(self) -> List[Dict]:
        if self.cursor is None:
            self.create_connection()
        
        try:
            self.cursor.execute("SELECT * FROM livros ORDER BY id DESC")
            rows = self.cursor.fetchall()
            
            books = []
            for row in rows:
                books.append({
                    'id': row[0],
                    'nome': row[1],
                    'preco': row[2],
                    'disponibilidade': row[3],
                    'avaliacao': row[4],
                    'data_coleta': row[5]
                })
            
            return books
        except sqlite3.Error as e:
            print(f"✗ Erro ao recuperar livros: {e}")
            return []
    
    def get_count(self) -> int:
        """Retorna o número total de livros no banco de dados."""
        if self.cursor is None:
            self.create_connection()
        
        try:
            self.cursor.execute("SELECT COUNT(*) FROM livros")
            return self.cursor.fetchone()[0]
        except sqlite3.Error as e:
            print(f"[ERRO] Erro ao contar livros: {e}")
            return 0
    
    def delete_all(self) -> None:
        """Deleta todos os livros do banco de dados (use com cuidado)."""
        if self.cursor is None:
            self.create_connection()
        
        try:
            self.cursor.execute("DELETE FROM livros")
            self.conn.commit()
            print("[OK] Todos os livros foram deletados")
        except sqlite3.Error as e:
            print(f"[ERRO] Erro ao deletar livros: {e}")
    
    def close(self) -> None:
        """Fecha a conexão com o banco de dados."""
        if self.conn:
            self.conn.close()
            print("[OK] Conexão com banco de dados fechada")


def setup_database(db_name: str = "books.db") -> BookDatabase:
    """
    Função auxiliar para configurar o banco de dados.
    
    Args:
        db_name: Nome do arquivo do banco de dados
    
    Returns:
        Instância de BookDatabase pronta para usar
    """
    db = BookDatabase(db_name)
    db.create_connection()
    db.create_table()
    return db
