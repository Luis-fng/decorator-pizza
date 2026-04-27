from abc import ABC, abstractmethod  # importa ferramentas pra criar classes "modelo" (que servem de base)

# Interface base
class Pizza(ABC):  # cria uma classe abstrata chamada Pizza (tipo um molde geral)
    @abstractmethod  # obriga quem herdar a implementar esse método
    def descricao(self):  # metodo que vai dizer o que tem na pizza
        pass  # aqui não faz nada, só define que precisa exitir

    @abstractmethod  # outro método obrigatório
    def custo(self):  # método que vai calcular o preço
        pass  # também não faz nada aqui

# Pizza base
class PizzaBase(Pizza):  # essa aqui é a pizza "pura", sem nada
    def descricao(self):  # implementa o método descricao
        return "Pizza Base"  # retorna o nome da pizza
    def custo(self):  # implementa o método custo
        return 20.0  # preço incial da pizza

# Decorator base
class IngredienteDecorator(Pizza):  # base pra todos os ingredientes
    def __init__(self, pizza):  # recebe uma pizza (ou outra camada)
        self.pizza = pizza  # guarda essa pizza pra usar depois

# Ingredientes
class Queijo(IngredienteDecorator):  # classe do queijo
    def descricao(self):  # método de descrição
        return self.pizza.descricao() + ", Queijo"  # pega o que ja tinha e adiciona queijo
    def custo(self):  # método de custo
        return self.pizza.custo() + 5.0  # soma 5 reais

class Calabresa(IngredienteDecorator):  # classe da calabresa
    def descricao(self):  # descrição
        return self.pizza.descricao() + ", Calabresa"  # adiciona calabresa na descrição
    def custo(self):  # custo
        return self.pizza.custo() + 7.0  # soma 7 reais

class Bacon(IngredienteDecorator):  # classse do bacon
    def descricao(self):  # descrição
        return self.pizza.descricao() + ", Bacon"  # adiciona bacon
    def custo(self):  # custo
        return self.pizza.custo() + 8.0  # soma 8 reais

class BordaRecheada(IngredienteDecorator):  # classe da borda recheada
    def descricao(self):  # descrição
        return self.pizza.descricao() + ", Borda Recheada"  # adiciona borda recheada
    def custo(self):  # custo
        return self.pizza.custo() + 6.0  # soma 6 reais


# Uso do sistema
if __name__ == "__main__":  # isso aqui garante que só roda quando você executa o arquivo direto
    pizza = PizzaBase()  # começa com a pizza simples
    pizza = Queijo(pizza)  # adiciona queijo (vira uma nova "camada")
    pizza = Calabresa(pizza)  # adiciona calabresa por cima
    pizza = BordaRecheada(pizza)  # adiciona bodra recheada também
    print("Descrição:", pizza.descricao())  # mostra tudo que tem na pizza
    print("Custo Total: R$", pizza.custo())  # mostra o preço final