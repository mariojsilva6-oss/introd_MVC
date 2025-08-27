import tkinter as tk
from tkinter import ttk, messagebox
from controller.livro_controller import LivroController


class LivroView:
    def __init__(self, controller):
        self.controller = controller
        self._show_livros_tela()

    @staticmethod
    def iniciar_login_banco():
        def conectar ():
            db_config = {
                "dbname": dbname_entry.get(),
                "user": user_entry.get(),
                "password": password_entry.get(),
                "host": host_entry.get(),
                "port": port_entry.get()
            }
            try:
                controller = LivroController(db_config)
                login_win.detroy()
                LivroView(controller)
            except Exception as e:
                messagebox.showerror("Erro de conexão", str(e))

        login_win = tk.Tk()
        login_win.title("Conectar ao Banco de Dados")
        login_win.geometry("400x300")

        tk.Label(login_win, text = "Dbname:").pack(pady=2)
        dbname_entry = tk.Entry(login_win)
        dbname_entry.pack()

        tk.Label(login_win, text = "User:").pack(pady=2)
        user_entry = tk.Entry(login_win)
        user_entry.pack()

        tk.Label(login_win, text = "Password:").pack(pady=2)
        password_entry = tk.Entry(login_win)
        password_entry.pack()

        tk.Label(login_win, text = "Host:").pack(pady=2)
        host_entry = tk.Entry(login_win)
        host_entry.pack()

        tk.Label(login_win, text = "Port:").pack(pady=2)
        port_entry = tk.Entry(login_win)
        port_entry.pack()

        tk.Button(login_win, text="Conectar", command=conectar).pack(pady=15)
        login_win.mainloop()

    def _show_livros_tela(self):
        livros = self.controller.listar_livros()
        win = tk.Tk()
        win.title("Livros cadastrados")
        win.geometry("700x400")

        columns = ("ID", "Titulo", "Autor", "Ano", "ISBN")
        tree = ttk.Treeview(win, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col.capitalize())
            tree.column(col, width=120)
        for livro in livros:
            tree.insert("", tk.END, values=(livro.id, livro.titulo, livro.autor, livro.ano, livro.isbn))
        tree.pack(expand=True, fill="both")

        win.mainloop()