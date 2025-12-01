from xmlrpc.server import SimpleXMLRPCServer

class ServidorCompleto:
    _metodos_rpc = ['buscar', 'somar', 'subtrair', 'multiplicar']

    def __init__(self, direcao):
        self._servidor = SimpleXMLRPCServer(direcao, allow_none=True)
        self._servidor.register_introspection_functions()
        
        # DADOS DA AGENDA
        self.agenda = {
            'Atila': '84 9 9874 9658',
            'Nicson': '84 9 9135 8465',
            'Allyson': '84 9 9486 5132'
        }

        for metodo in self._metodos_rpc:
            self._servidor.register_function(getattr(self, metodo))

    # --- LÓGICA DA AGENDA (ATUALIZADA) ---
    def buscar(self, termo):
        if not termo:
            return "Digite algo para buscar."

        # Transforma o que o usuário digitou em minúsculo e remove espaços nas pontas
        termo_busca = termo.strip().lower() 
        
        # Remove espaços internos caso seja busca por telefone (ex: "9 999" vira "9999")
        termo_busca_num = termo_busca.replace(" ", "")

        # Percorre toda a agenda verificando chave (nome) e valor (telefone)
        for nome_real, telefone_real in self.agenda.items():
            
            # Verifica NOME (tudo minúsculo para ignorar maiúsculas/minúsculas)
            if nome_real.lower() == termo_busca:
                return f"✅ Encontrado!\nNome: {nome_real}\nTelefone: {telefone_real}"
            
            # Verifica TELEFONE (ignorando espaços)
            if telefone_real.replace(" ", "") == termo_busca_num:
                return f"✅ Encontrado por Telefone!\nTelefone: {telefone_real}\nPertence a: {nome_real}"

        return "❌ Contato não encontrado."

    # --- LÓGICA DA CALCULADORA ---
    def somar(self, x, y): return x + y
    def subtrair(self, x, y): return x - y
    def multiplicar(self, x, y): return x * y

    def iniciar_servidor(self):
        self._servidor.serve_forever()

if __name__ == '__main__':
    rpc = ServidorCompleto(('', 20064))
    print("Servidor RPC (Case Insensitive) ONLINE...")
    rpc.iniciar_servidor()