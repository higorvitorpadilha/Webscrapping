📚 BookScraper – Web Scraping com Python

Projeto completo de web scraping desenvolvido em Python para coleta automatizada de dados do site books.toscrape.com
.

O sistema navega por todas as páginas e extrai informações estruturadas dos livros, armazenando os dados para análise posterior.

🚀 Funcionalidades
Coleta automatizada de 1000 livros
Extração de:
📖 Nome
💷 Preço
📦 Disponibilidade
⭐ Avaliação (1 a 5 estrelas)
Armazenamento em:
CSV (livros.csv)
SQLite (books.db)
Estatísticas automáticas:
Preço médio
Preço mínimo/máximo
Avaliação média
Scripts auxiliares para:
Visualização de dados
Análises avançadas
Exemplos de uso
Arquitetura modular (scraper, banco, config, validação)
🛠️ Tecnologias
Python
Requests
BeautifulSoup4
Pandas
SQLite

📂 Estrutura do Projeto
├── main.py                 # Execução principal
├── scraper.py              # Lógica de scraping
├── database.py             # Manipulação do banco SQLite
├── config.py               # Configurações
├── validar.py              # Validação de dados
├── view_data.py            # Visualização
├── analise_avancada.py     # Análises
├── exemplos.py             # Exemplos de uso
├── requirements.txt        # Dependências
├── setup.py                # Setup alternativo
├── livros.csv              # Saída CSV
├── books.db                # Banco SQLite

⚙️ Como Executar
1. Clonar o repositório
   
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio

3. Instalar dependências:
pip install -r requirements.txt

Ou:

python setup.py
3. Executar o scraping
python main.py

📌 Resultado:

livros.csv
books.db
4. Visualizar e analisar dados (opcional)
python view_data.py
python exemplos.py
python analise_avancada.py
📊 Exemplo de Saída
Total de livros: 1000
Preço médio: £35.07
Avaliação média: 2.92/5
Preço: £10.00 até £59.99
🔍 Personalização

O projeto é totalmente adaptável para outros sites.

Para modificar:

Edite scraper.py
Ajuste:
URL base
Seletores HTML
Estrutura de navegação
⚠️ Boas Práticas de Web Scraping

Antes de fazer scraping em qualquer site:

Verifique permissões:
https://site.com/robots.txt
Utilize:
Headers (User-Agent)
Delay entre requisições
Tratamento de erros

🚫 Evite sobrecarregar servidores

📌 Diferenciais do Projeto
Código organizado e modular
Separação clara de responsabilidades
Pronto para escalar para projetos reais
Boas práticas de scraping implementadas
👨‍💻 Autor

Desenvolvido por Higor Padilha 🚀
📎 [](https://www.linkedin.com/in/higor-padilha-41aaa4236/)
