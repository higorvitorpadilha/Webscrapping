"""Configurações do projeto."""

# Scraper
BASE_URL = "http://books.toscrape.com/"
REQUEST_DELAY = 0.5
REQUEST_TIMEOUT = 10
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
)

# Banco de dados
DATABASE_NAME = "books.db"
TABLE_NAME = "livros"
AUTO_COMMIT = True

# CSV
CSV_FILENAME = "livros.csv"
CSV_ENCODING = 'utf-8'
CSV_SEPARATOR = ','

# Validação
MIN_PRICE = 0.0
MAX_PRICE = 1000.0
MIN_RATING = 0.0
MAX_RATING = 5.0

# ═══════════════════════════════════════════════════════════════════════════════
# CONFIGURAÇÕES AVANÇADAS
# ═══════════════════════════════════════════════════════════════════════════════

# Número máximo de tentativas ao fazer requisição
MAX_RETRIES = 3

# Usar cache de páginas já visitadas
USE_CACHE = False

# Limpar banco de dados anterior antes de novo scraping
CLEAR_DB_ON_START = False

# Gerar backup do banco antes de inserção
BACKUP_DB = True

# ═══════════════════════════════════════════════════════════════════════════════
# EXEMPLO: COMO USAR ESTE ARQUIVO
# ═══════════════════════════════════════════════════════════════════════════════

"""
No seu script, importe as configurações:

    from config import DATABASE_NAME, CSV_FILENAME, REQUEST_DELAY
    
    # Use as constantes
    print(f"Database: {DATABASE_NAME}")
    print(f"CSV: {CSV_FILENAME}")
    
    # Para modificar em tempo de execução:
    from config import *
    REQUEST_DELAY = 2.0  # Aumentar delay para 2 segundos
"""
