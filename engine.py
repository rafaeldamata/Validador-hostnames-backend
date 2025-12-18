# engine.py

class WhitelistEngine:
    def __init__(self):
        # Usamos um 'set' por ser uma Hash Table (busca O(1)), 
        # ideal para validar 1 milhão de entradas sem travar[cite: 5, 50].
        self.whitelist = set()

    def carregar_whitelist(self, lista_hostnames: list):
        """
        Aplica a lógica de Domínio Invertido.
        Exemplo: 'google.com' vira 'com.google' para busca por especificidade.
        """
        for host in lista_hostnames:
            partes = host.lower().strip().split('.')
            host_invertido = ".".join(reversed(partes))
            self.whitelist.add(host_invertido)

    def checar_permissao(self, hostname: str) -> bool:
        """
        Validação imediata na whitelist[cite: 10, 20].
        Busca o match mais preciso em tempo de resposta baixíssimo[cite: 26, 27].
        """
        partes = hostname.lower().strip().split('.')
        host_invertido = ".".join(reversed(partes))
        
        # Verifica se o domínio invertido exato está no set
        return host_invertido in self.whitelist

# Instância global para ser usada pelo main.py
engine = WhitelistEngine()