from .config import GAConfig
from .population import create_population
from .fitness import calculate_fitness
from .selection import roulette_wheel, rank_selection
from .crossover import crossover
from .mutation import mutation

import numpy as np
import random


def genetic_algorithm(config: GAConfig, verbose: bool = False) -> tuple:
    """
    Implements the full genetic algorithm using either
    roulette wheel selection or rank-based selection.

    Output:
        Final population, best fitness at each generation,
        and average fitness at each generation.
    """

    # Set random seeds for reproducibility
    if config.seed is not None:
        random.seed(config.seed)
        np.random.seed(config.seed)

    # Generate the initial population
    pop = create_population(config)

    # Store fitness statistics for each generation
    best_fitness = []
    avg_fitness = []

    for i in range(config.generations):
        if verbose:
            print(f"Generation: {i+1}\n=======================")

        #1 Calculate fitness for every chromosome
        fitness_scores = np.array([
            calculate_fitness(chromosome, config.bit_length)
            for chromosome in pop
        ])

        # Record best and average fitness
        best_fitness.append(np.max(fitness_scores))
        avg_fitness.append(np.mean(fitness_scores))

        #2 Shift fitness scores to positive values
        adjusted_fitness = fitness_scores - np.min(fitness_scores) + 1e-10

        # Convert adjusted fitness into probabilities
        probabilities = adjusted_fitness / np.sum(adjusted_fitness)

        #3 Stop after evaluating the final generation
        if i == config.generations - 1:
            break

        # Store the offspring for the next generation
        new_population = []

        # Generate offspring until the population is full
        while len(new_population) < config.population_size:

            # Select two parents using the specified method
            if config.selection_method == "rank":
                parent1, parent2 = rank_selection(
                    pop, fitness_scores, 2
                )

            elif config.selection_method == "roulette":
                parent1, parent2 = roulette_wheel(
                    pop, probabilities, 2
                )

            else:
                raise ValueError("Invalid selection method")

            # Perform crossover
            child1, child2 = crossover(
                parent1, parent2, config
            )

            # Perform mutation
            child1 = mutation(child1, config)
            child2 = mutation(child2, config)

            # Add offspring to the new population
            new_population.extend([child1, child2])

        # Replace the old population
        pop = new_population[:config.population_size]

    return (pop, best_fitness, avg_fitness)