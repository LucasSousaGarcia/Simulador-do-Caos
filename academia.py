import random

class Academia:
    def __init__(self):
        self.halteres = [i for i in range(10, 36) if i % 2 == 0] # Halteres de 10 a 34 kg, apenas pares
        self.porta_halteres = {} # Dicionário para armazenar a relação entre portas e halteres
        self.reiniciar_o_dia() # Inicializa as portas com os halteres correspondentes no início do dia

    def reiniciar_o_dia(self):
        self.porta_halteres = {i: i for i in self.halteres} # Cada porta tem um haltere correspondente

    def listar_halters(self):
        return [i for i in self.porta_halteres.values() if i != 0] # Lista de halteres disponíveis nas portas (excluindo os que foram pegos)
    
    def listar_espacos(self):
        return [k for k, v in self.porta_halteres.items() if v == 0] # Lista de portas vazias (sem halteres)

    def pegar_halter(self, peso):
        halt_pos = list(self.porta_halteres.values()).index(peso) # Encontra a posição do haltere desejado
        key_halt = list(self.porta_halteres.keys())[halt_pos] # Encontra a porta correspondente ao haltere desejado
        self.porta_halteres[key_halt] = 0 # Marca a porta como vazia (haltere foi pegue)
        return peso
    
    def devolver_halter(self, pos, peso):
        self.porta_halteres[pos] = peso # Devolve o haltere para a porta correspondente
    
    def calcular_caos(self):
        num_caos = [i for i, j in self.porta_halteres.items() if i != j] # Contagem de portas que estão em caos (haltere não corresponde à porta)]
        return (len(num_caos) / len(self.porta_halteres)) * 100 # Retorna a proporção de caos em porcentagem

class Usuario:
    def __init__(self, tipo, academia):
        self.tipo = tipo # Tipo de usuário (1 - Normal | 2 - Bagunceiro)
        self.academia = academia
        self.peso = 0

    def iniciar_treino(self):
        lista_pesos = self.academia.listar_halters()
        self.peso = random.choice(lista_pesos) # Escolhe um haltere aleatório para pegar
        self.academia.pegar_halter(self.peso) # Pega o haltere 
        
    def finalizar_treino(self):
        espacos = self.academia.listar_espacos()
        
        if self.tipo == 1: 
            if self.peso in espacos:
                self.academia.devolver_halter(self.peso, self.peso) # Devolve o haltere para a porta correta
            else:
                pos = random.choice(espacos) # Escolhe uma porta aleatória para devolver o haltere (caos)
                self.academia.devolver_halter(pos, self.peso) # Devolve o haltere para uma porta aleatória (caos)

        if self.tipo == 2:
            pos = random.choice(espacos) # Escolhe uma porta aleatória para devolver o haltere (caos)
            self.academia.devolver_halter(pos, self.peso) # Devolve o haltere para uma porta aleatória (caos)
        self.peso = 0 # Reseta o peso do usuário após finalizar o treino


corpoSaude = Academia()
unsuarios = [Usuario(1, corpoSaude) for i in range (5)] # Cria 10 usuários normais e 1 usuário bagunceiro
unsuarios += [Usuario(2, corpoSaude) for i in range (5)] # Cria 10 usuários normais e 1 usuário bagunceiro
random.shuffle(unsuarios) # Embaralha a lista de usuários para simular a ordem de treino 

lista_caos = [] # Lista para armazenar a proporção de caos em cada dia de treino

for k in range (50): # Simula 50 dias de treino na academia
    corpoSaude.reiniciar_o_dia() # Reinicia o dia, reabastecendo os halteres nas portas
    for i in range(10):
     random.shuffle(unsuarios) # Embaralha a lista de usuários para simular a ordem de treino
    for usuario in unsuarios:
        usuario.iniciar_treino() # Cada usuário inicia seu treino pegando um haltere
    for usuario in unsuarios:
        usuario.finalizar_treino() # Cada usuário finaliza seu treino devolvendo o haltere
    lista_caos += [corpoSaude.calcular_caos()] # Armazena a proporção de caos após cada dia de treino

print(corpoSaude.porta_halteres) # Imprime os halteres disponíveis após o treino dos usuários
print(f"Proporção de caos na academia: {corpoSaude.calcular_caos():.2f}%") # Imprime a proporção de caos na academia após o treino dos usuários 

import seaborn as sns
import matplotlib.pyplot as plt

sns.histplot(lista_caos, kde=True) # Plota um histograma dos halteres disponíveis nas portas após o treino dos usuários
plt.show() # Exibe o gráfico do histograma dos halteres disponíveis nas portas após o treino dos usuários