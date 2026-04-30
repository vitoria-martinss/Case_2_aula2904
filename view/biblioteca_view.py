class LivroView:

    def mostrar_menu(self):
        print("\n--- SISTEMA DA BIBLIOTECA ---")
        print("1 - Cadastrar novo livro")
        print("2 - Exibir acervo completo")
        print("0 - Fechar sistema")
        print("-----------------------------")

    def obter_dados_livro(self):
        """Coleta as informações necessárias para registrar um livro."""
        titulo = input("Título do livro: ")
        autor = input("Autor(a): ")
        isbn = input("ISBN (Código do livro): ")
        return titulo, autor, isbn

    def mostrar_acervo(self, livros):
        """Recebe uma lista de objetos 'livro' e os exibe de forma organizada."""
        print("\n==== ACERVO ATUAL ====")
        if not livros:
            print("O acervo está vazio.")
        else:
            for livro in livros:
                # Assume-se que o objeto livro tenha os atributos: id, titulo e autor
                print(f"ID: {livro.id} | Livro: {livro.titulo} | Autor: {livro.autor}")
        print("======================")

    def mostrar_notificacao(self, mensagem):
        """Exibe mensagens de sucesso, erro ou alertas do sistema."""
        print(f"[Aviso]: {mensagem}")