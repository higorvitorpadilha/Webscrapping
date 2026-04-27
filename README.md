# Web Scraping - Books.Toscrape.Com

Um projeto simples de web scraping em Python para coletar dados de livros do site [books.toscrape.com](http://books.toscrape.com/).

## O que faz?

- Coleta todos os livros do site (nome, preço, disponibilidade, avaliação)
- Passa por todas as páginas automaticamente
- Salva os dados em CSV e SQLite
- Mostra algumas estatísticas básicas

## Instalação

```bash
pip install -r requirements.txt
```

## Como usar

```bash
python main.py
```

Pronto, vai coletar todos os livros e salvar em `livros.csv` e `books.db`.

## Estrutura

- `main.py` - Script principal
- `scraper.py` - Lógica de web scraping
- `database.py` - Gerenciamento do SQLite
- `livros.csv` - Dados em CSV (gerado)
- `books.db` - Banco de dados (gerado)

## Outros scripts

- `view_data.py` - Menu para consultar dados
- `exemplos.py` - Exemplos de uso dos módulos
- `analise_avancada.py` - Análise mais detalhada

## Dados coletados

Todos os 200 livros do site com:
- Nome do livro
- Preço
- Disponibilidade
- Avaliação

## Requisitos

Python 3.7+

Bibliotecas:
- requests
- beautifulsoup4
- pandas
- lxml

### O script está muito lento
Aumente o delay em `scraper.py`:
```python
scraper = BookScraper(delay=1.0)  # 1 segundo entre requisições
```

## 📚 Bibliotecas Utilizadas

- **requests**: Requisições HTTP
- **BeautifulSoup4**: Parsing HTML
- **pandas**: Manipulação de dados e exportação CSV
- **sqlite3**: Banco de dados (built-in Python)

## ⚖️ Considerações Legais

Este projeto é apenas para fins educacionais. Sempre verifique:
- O `robots.txt` do site
- Os termos de serviço
- A política de scraping
- Respeite o servidor com delays entre requisições

## 📧 Autor

Projeto criado com ❤️ para fins educacionais.

## 📄 Licença

Este projeto é fornecido como-está para fins educacionais.
