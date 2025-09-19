import numpy as np

# --- Parâmetros do Algoritmo ---
POPULATION_SIZE = 10       # Número de anticorpos (soluções)
TARGET = 50                # O nosso "antígeno" (número alvo)
MAX_GENERATIONS = 10       # Número de iterações para a busca
CLONE_RATE = 3             # Quantas vezes clonar o melhor anticorpo
MUTATION_RATE = 5          # Intensidade da mutação

# --- Inicialização ---
# Cria uma população inicial de 10 anticorpos (números aleatórios de 0 a 100)
population = np.random.uniform(0, 100, POPULATION_SIZE)
print("População inicial:", np.round(population, 2))

# --- Loop Principal do Algoritmo ---
for generation in range(MAX_GENERATIONS):
    # 1. Avaliação (Cálculo da Afinidade)
    # A "afinidade" é o quão perto cada número está do alvo (50)
    # Quanto mais perto, maior a afinidade (fitness)
    fitness = 1 / (1 + np.abs(population - TARGET))

    # 2. Seleção do Melhor Anticorpo
    # Encontra o índice do anticorpo com a maior afinidade
    best_antibody_index = np.argmax(fitness)
    best_antibody = population[best_antibody_index]

    # 3. Clonagem e Hipermutação
    cloned_antibodies = []
    # Clona o melhor anticorpo várias vezes
    for _ in range(CLONE_RATE):
        clone = best_antibody
        # Aplica uma mutação (pequena mudança aleatória)
        mutated_clone = clone + np.random.normal(0, MUTATION_RATE)
        cloned_antibodies.append(mutated_clone)
    
    # 4. Seleção e Substituição
    # A nova população é formada pelo melhor anticorpo clonado e mutado
    population = np.array(cloned_antibodies)

    # Exibe o progresso
    best_current_solution = best_antibody
    best_distance = np.abs(best_current_solution - TARGET)
    print(f"\nGeração {generation+1}: Melhor número = {best_current_solution:.2f}, Distância do alvo = {best_distance:.2f}")

# --- Resultados Finais ---
print("\nAlgoritmo finalizado!")
print(f"Número final encontrado: {best_antibody:.2f}")
print(f"Distância final do alvo (50): {np.abs(best_antibody - TARGET):.2f}")