import tkinter as tk
from tkinter import messagebox
import xmlrpc.client
import time

# IMPORTANDO O NOSSO "CSS"
import estilos as style

class ClienteRPC:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Integrado RPC")
        
        geom = f"{style.CONFIG['largura_janela']}x{style.CONFIG['altura_janela']}"
        self.root.geometry(geom)
        self.root.configure(bg=style.CORES['fundo_janela'])
        
        try:
            self.proxy = xmlrpc.client.ServerProxy("http://localhost:20064/")
        except:
            messagebox.showerror("Erro", "Falha ao conectar no servidor RPC")

        self.setup_sidebar()
        self.setup_area_conteudo()

        self.frame_agenda = self.montar_tela_agenda()
        self.frame_calc = self.montar_tela_calculadora()

        self.mostrar_agenda()

    def setup_sidebar(self):
        self.sidebar = tk.Frame(self.root, bg=style.CORES['fundo_sidebar'], width=style.CONFIG['largura_sidebar'])
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="MENU PRINCIPAL", 
                 bg=style.CORES['fundo_sidebar'], fg=style.CORES['texto_secundario'],
                 font=("Arial", 9, "bold")).pack(anchor="w", padx=20, pady=(30, 10))

        self.criar_botao_menu("👤 Agenda", self.mostrar_agenda)
        self.criar_botao_menu("🧮 Calculadora", self.mostrar_calculadora)
        
        tk.Frame(self.sidebar, bg=style.CORES['fundo_sidebar']).pack(fill="both", expand=True)
        self.criar_botao_menu("❌ Sair", self.root.quit, cor_texto=style.CORES['botao_vermelho'])

    def criar_botao_menu(self, texto, comando, cor_texto=style.CORES['texto_principal']):
        btn = tk.Button(self.sidebar, text=texto, command=comando,
                        bg=style.CORES['fundo_sidebar'], fg=cor_texto,
                        font=style.FONTES['texto'], bd=0, cursor="hand2", anchor="w", padx=20)
        btn.pack(fill="x", ipady=10)
        btn.bind("<Enter>", lambda e: btn.configure(bg="#333333"))
        btn.bind("<Leave>", lambda e: btn.configure(bg=style.CORES['fundo_sidebar']))

    def setup_area_conteudo(self):
        self.area_conteudo = tk.Frame(self.root, bg=style.CORES['fundo_janela'])
        self.area_conteudo.pack(side="right", fill="both", expand=True, padx=style.CONFIG['padding_padrao'], pady=style.CONFIG['padding_padrao'])

    def mostrar_agenda(self):
        self.frame_calc.pack_forget()
        self.frame_agenda.pack(fill="both", expand=True)
        self.entry_busca.focus()

    def mostrar_calculadora(self):
        self.frame_agenda.pack_forget()
        self.frame_calc.pack(fill="both", expand=True)
        self.n1.focus()

    # --- TELA AGENDA ---
    def montar_tela_agenda(self):
        frame = tk.Frame(self.area_conteudo, bg=style.CORES['fundo_janela'])
        
        tk.Label(frame, text="Agenda Telefônica", font=style.FONTES['titulo'], 
                 bg=style.CORES['fundo_janela'], fg=style.CORES['texto_principal']).pack(anchor="w", pady=(0, 20))

        self.entry_busca = tk.Entry(frame, font=style.FONTES['texto'], bg=style.CORES['input_bg'], 
                                    fg="white", bd=0, relief="flat", highlightthickness=2, highlightbackground=style.CORES['input_bg'], highlightcolor=style.CORES['botao_azul'])
        self.entry_busca.pack(fill="x", ipady=8)
        
        self.entry_busca.bind('<Return>', lambda event: self.acao_buscar())

        btn = tk.Button(frame, text="BUSCAR CONTATO", command=self.acao_buscar,
                        bg=style.CORES['botao_azul'], fg="white", font=style.FONTES['botao'], bd=0, cursor="hand2")
        btn.pack(fill="x", ipady=8, pady=10)
        # Adicionando suporte a ENTER no botão da agenda também
        btn.bind('<Return>', lambda e: self.acao_buscar())

        self.lbl_res_agenda = tk.Label(frame, text="Digite um nome ou telefone...", 
                                       font=style.FONTES['codigo'], bg=style.CORES['fundo_janela'], 
                                       fg=style.CORES['texto_secundario'], justify="left")
        self.lbl_res_agenda.pack(pady=20)
        return frame

    # --- TELA CALCULADORA ---
    def montar_tela_calculadora(self):
        frame = tk.Frame(self.area_conteudo, bg=style.CORES['fundo_janela'])
        
        tk.Label(frame, text="Calculadora Remota", font=style.FONTES['titulo'], 
                 bg=style.CORES['fundo_janela'], fg=style.CORES['texto_principal']).pack(anchor="w", pady=(0, 20))

        self.n1 = self.criar_input_calc(frame, "Primeiro Número:")
        self.n2 = self.criar_input_calc(frame, "Segundo Número:")

        # Atalho: Se der Enter direto nos inputs, soma (padrão)
        self.n1.bind('<Return>', lambda event: self.acao_calcular('soma'))
        self.n2.bind('<Return>', lambda event: self.acao_calcular('soma'))

        btn_container = tk.Frame(frame, bg=style.CORES['fundo_janela'])
        btn_container.pack(fill="x", pady=20)
        
        # Botões de Operação
        self.criar_btn_calc(btn_container, "+", 'soma', 0)
        self.criar_btn_calc(btn_container, "-", 'subtracao', 1)
        self.criar_btn_calc(btn_container, "x", 'multiplicacao', 2)

        self.lbl_res_calc = tk.Label(frame, text="0", font=("Segoe UI", 30, "bold"), 
                                     bg=style.CORES['fundo_janela'], fg=style.CORES['botao_azul'])
        self.lbl_res_calc.pack(pady=20)
        return frame

    def criar_input_calc(self, parent, texto):
        tk.Label(parent, text=texto, font=style.FONTES['texto'], 
                 bg=style.CORES['fundo_janela'], fg=style.CORES['texto_secundario']).pack(anchor="w")
        # Adicionado highlight para ver onde está o cursor
        entry = tk.Entry(parent, font=style.FONTES['texto'], bg=style.CORES['input_bg'], fg="white", bd=0,
                         highlightthickness=2, highlightbackground=style.CORES['input_bg'], highlightcolor=style.CORES['botao_azul'])
        entry.pack(fill="x", ipady=5, pady=(0, 15))
        return entry

    # --- AQUI ESTÁ A MÁGICA DO TAB + ENTER ---
    def criar_btn_calc(self, parent, texto, op, col):
        btn = tk.Button(parent, text=texto, bg=style.CORES['input_bg'], fg="white", 
                  font=style.FONTES['botao'], bd=0, width=10, cursor="hand2",
                  command=lambda: self.acao_calcular(op))
        
        btn.grid(row=0, column=col, padx=5)

        # 1. Permitir usar a tecla ENTER para ativar o botão
        btn.bind('<Return>', lambda e: self.acao_calcular(op))

        # 2. Efeitos visuais quando usar o TAB (Foco)
        # Quando entra no foco (TAB), fica Azul Claro (estilo Hover)
        btn.bind('<FocusIn>', lambda e: btn.configure(bg=style.CORES['botao_hover']))
        # Quando sai do foco, volta a ser cinza escuro
        btn.bind('<FocusOut>', lambda e: btn.configure(bg=style.CORES['input_bg']))

    # --- AÇÕES ---
    def acao_buscar(self):
        termo = self.entry_busca.get()
        self.lbl_res_agenda['text'] = "⌛ Buscando..."
        self.lbl_res_agenda['fg'] = "#ffaa00"
        self.root.update()
        
        try:
            resp = self.proxy.buscar(termo)
            self.lbl_res_agenda['text'] = resp
            if "Não encontrado" in resp or "Digite algo" in resp:
                self.lbl_res_agenda['fg'] = style.CORES['botao_vermelho']
            else:
                self.lbl_res_agenda['fg'] = style.CORES['botao_verde']
        except:
            self.lbl_res_agenda['text'] = "Erro de conexão."
            self.lbl_res_agenda['fg'] = style.CORES['botao_vermelho']

    def acao_calcular(self, op):
        try:
            v1, v2 = float(self.n1.get()), float(self.n2.get())
            
            self.lbl_res_calc['text'] = "..."
            self.root.update()

            if op == 'soma': r = self.proxy.somar(v1, v2)
            elif op == 'subtracao': r = self.proxy.subtrair(v1, v2)
            elif op == 'multiplicacao': r = self.proxy.multiplicar(v1, v2)
            
            self.lbl_res_calc['text'] = str(r)
        except:
            messagebox.showwarning("Erro", "Verifique os números ou a conexão.")

if __name__ == "__main__":
    root = tk.Tk()
    app = ClienteRPC(root)
    root.mainloop()