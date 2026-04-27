"""Web scraper para books.toscrape.com"""

import requests
from bs4 import BeautifulSoup
import time
from typing import List, Dict, Optional


class BookScraper:
    BASE_URL = "http://books.toscrape.com/"
    
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                      '(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Connection': 'keep-alive'
    }
    
    def __init__(self, delay: float = 0.5):
        self.delay = delay
        self.session = requests.Session()
        self.session.headers.update(self.HEADERS)
    
    def fetch_page(self, url: str) -> Optional[BeautifulSoup]:
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except requests.RequestException as e:
            print(f"Erro ao buscar {url}: {e}")
            return None
    
    def extract_rating(self, rating_class: str) -> float:
        rating_map = {
            'One': 1.0, 'Two': 2.0, 'Three': 3.0,
            'Four': 4.0, 'Five': 5.0
        }
        return rating_map.get(rating_class, 0.0)
    
    def parse_price(self, price_str: str) -> float:
        try:
            price = float(price_str.replace('£', '').strip())
            return price
        except ValueError:
            return 0.0
    
    def scrape_books_from_page(self, soup: BeautifulSoup) -> List[Dict]:
            Lista de dicionários com dados dos livros
        """
        books = []
        
        try:
            # Encontra todos os containers de livros
            book_containers = soup.find_all('article', class_='product_pod')
            
            for container in book_containers:
                try:
                    # Extrai o nome do livro
                    nome = container.find('h3').find('a')['title']
                    
                    # Extrai o preço
                    price_element = container.find('p', class_='price_color')
                    preco = self.parse_price(price_element.text)
                    
                    # Extrai a disponibilidade
                    availability_element = container.find('p', class_='instock availability')
                    disponibilidade = availability_element.text.strip()
                    
                    # Extrai a avaliação (rating)
                    rating_element = container.find('p', class_='star-rating')
                    rating_class = rating_element['class'][1]
                    avaliacao = self.extract_rating(rating_class)
                    
                    # Cria dicionário com os dados
                    book = {
                        'nome': nome,
                        'preco': preco,
                        'disponibilidade': disponibilidade,
                        'avaliacao': avaliacao
                    }
                    
                    books.append(book)
                
                except (AttributeError, KeyError, ValueError) as e:
                    print(f"[ERRO] Erro ao extrair dados de um livro: {e}")
                    continue
        
        except Exception as e:
            print(f"[ERRO] Erro ao fazer parsing da página: {e}")
        
        return books
    
    def get_next_page_url(self, soup: BeautifulSoup, current_url: str) -> Optional[str]:
        """
        Encontra a URL da próxima página.
        
        Args:
            soup: Objeto BeautifulSoup da página atual
            current_url: URL da página atual
        
        Returns:
            URL da próxima página ou None se não existir
        """
        try:
            next_button = soup.find('li', class_='next')
            if next_button:
                next_link = next_button.find('a')['href']
                # Constrói a URL completa
                next_url = urljoin(current_url, next_link)
                return next_url
            return None
        except (AttributeError, KeyError):
            return None
    
    def scrape_all_books(self) -> List[Dict]:
        """
        Faz scraping de TODOS os livros do site, navegando por todas as páginas.
        
        Returns:
            Lista com dados de todos os livros coletados
        """
        all_books = []
        current_url = self.BASE_URL + "index.html"
        page_number = 1
        
        print("\n" + "="*60)
        print("Iniciando coleta de livros...")
        print("="*60 + "\n")
        
        while current_url:
            print(f"[PAGINA {page_number}] Processando página {page_number}...", end=" ", flush=True)
            
            # Busca a página
            soup = self.fetch_page(current_url)
            
            if not soup:
                print("[ERRO] Erro ao buscar página")
                break
            
            # Extrai livros da página
            books = self.scrape_books_from_page(soup)
            all_books.extend(books)
            
            print(f"[OK] {len(books)} livros encontrados")
            
            # Procura próxima página
            next_url = self.get_next_page_url(soup, current_url)
            current_url = next_url
            page_number += 1
            
            # Aguarda antes da próxima requisição (respeita o servidor)
            if current_url:
                time.sleep(self.delay)
        
        print("\n" + "="*60)
        print(f"[CONCLUIDO] Coleta concluída! Total de {len(all_books)} livros encontrados")
        print("="*60 + "\n")
        
        return all_books
    
    def close(self) -> None:
        """Fecha a sessão HTTP."""
        self.session.close()


def scrape_books(delay: float = 0.5) -> List[Dict]:
    """
    Função auxiliar para fazer scraping dos livros.
    
    Args:
        delay: Tempo de espera entre requisições
    
    Returns:
        Lista com dados de todos os livros coletados
    """
    scraper = BookScraper(delay=delay)
    try:
        books = scraper.scrape_all_books()
        return books
    finally:
        scraper.close()
