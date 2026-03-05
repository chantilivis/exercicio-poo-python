
class Livro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    
    def mostrar(self):
        print(f"Livro: {self.titulo} - {self.autor}")

    def ler(self):
        print(f"Lendo as {self.paginas} páginas de {self.titulo}...")


livro1 = Livro("Dom Casmurro", "Machado de Assis", 200)
livro2 = Livro("O Hobbit", "Tolkien", 300)


livro1.mostrar()
livro1.ler()

livro2.mostrar()
livro2.ler()