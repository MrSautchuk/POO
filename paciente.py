class Paciente:
    """
    Implementação de um paciente de clinica de emagrecimento
    """
    def __init__(self, nome:str, idade:int, altura:float, peso:float):
        self.nome = nome
        self.idade = idade
        self.altura = altura
        self.peso = peso
        self.IMC = calcular_imc()
        self.diagnostico = gerar_diagnostico()

        def calcular_imc(self):
            return self.peso / (self.altura * self.altura)

        def gerar_diagnostico(self):
            if self.IMC < 18.5:
                return "Abaixo do peso"
            elif self.IMC < 25:
                return "Peso normal"
            elif self.IMC < 30:
                return "Sobrepeso"
            elif self.IMC < 35:
                return "Obesidade I"
            elif self.IMC < 40:
                return "Obesidade II"
            else:
                return "Obesidade III"