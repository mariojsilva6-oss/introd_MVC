"""from controller.livro_controllers import Livrocontroller
def main():
    db_config = {
        "dbname": "introd_mvc",
        "user": "postgres",
        "password": "wcc@2023",
        "host": "localhost",
        "port": "5432"
    }

    Livrocontroller = Livrocontroller(db_config)

    #exemplo de uso
    Livrocontroller.adicionar_livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1954, "978-0-261-10221-7")

    if __name__ == "__main__":
        main()
"""

from views.livro_views import LivroView

def main():
    LivroView.iniciar_login_banco()

if __name__ == "__main__":
    main()
