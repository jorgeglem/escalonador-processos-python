import json
import os

class Escalonador:
    def __init__(self):
        self.arquivo = 'dados_processos.json'
        self.lista_processos = self._carregar_disco()

    def _carregar_disco(self):
        """Lógica para persistência de dados: lê o estado anterior do sistema."""
        if os.path.exists(self.arquivo):
            with open(self.arquivo, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

    def salvar(self):
        """Ordena por prioridade (1-Maior, 3-Menor) e salva no arquivo JSON."""
        # A ordenação garante que o próximo da lista seja sempre o mais urgente
        self.lista_processos.sort(key=lambda x: x['prioridade'])
        with open(self.arquivo, 'w', encoding='utf-8') as f:
            json.dump(self.lista_processos, f, indent=4)

    def adicionar_processo(self, nome, prioridade):
        novo_processo = {
            "id": len(self.lista_processos) + 1,
            "nome": nome,
            "prioridade": int(prioridade)
        }
        self.lista_processos.append(novo_processo)
        self.salvar()

    def listar(self):
        print("\n--- FILA DE EXECUÇÃO ATUAL ---")
        if not self.lista_processos:
            print("CPU Ociosa. Nenhuma tarefa na fila.")
        for p in self.lista_processos:
            status = {1: "🔴 CRÍTICO", 2: "🟡 MÉDIO", 3: "🟢 BAIXO"}.get(p['prioridade'])
            print(f"ID: {p['id']} | [{status}] | Nome: {p['nome']}")

    def finalizar_tarefa(self):
        if self.lista_processos:
            # Remove o primeiro da lista (o de maior prioridade)
            removido = self.lista_processos.pop(0)
            self.salvar()
            print(f"\n[OK] Processo '{removido['nome']}' finalizado com sucesso.")
        else:
            print("\n[!] Não há processos para finalizar.")

    def _registrar_log(self, processo):
        """Gera um log histórico das tarefas concluídas."""
        with open("historico_execucao.txt", "a", encoding="utf-8") as log:
            log.write(f"CONCLUÍDO: {processo['nome']} | Prioridade: {processo['prioridade']}\n")

    def finalizar_tarefa(self):
        if self.lista_processos:
            removido = self.lista_processos.pop(0)
            self._registrar_log(removido) # <--- Adicione esta linha
            self.salvar()
            print(f"\n[OK] Processo '{removido['nome']}' finalizado e registrado no log.")

# Bloco de execução principal
if __name__ == "__main__":
    esc = Escalonador()
    while True:
        print("\n--- SISTEMA OPERACIONAL (SIMULADOR) ---")
        print("1. Escalonar novo processo")
        print("2. Visualizar fila de prioridade")
        print("3. Executar/Finalizar próximo processo")
        print("4. Sair")
        
        opcao = input("Selecione: ")
        
        if opcao == '1':
            n = input("Nome da tarefa: ")
            p = input("Prioridade (1-Urgente, 2-Alta, 3-Normal): ")
            esc.adicionar_processo(n, p)
        elif opcao == '2':
            esc.listar()
        elif opcao == '3':
            esc.finalizar_tarefa()
        elif opcao == '4':
            break