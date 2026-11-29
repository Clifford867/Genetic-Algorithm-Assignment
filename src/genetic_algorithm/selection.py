import numpy as np
from numpy.random import choice


def roulette_wheel(population: list[str], probabilities: list[float], amount: int) -> list[str]:
    """
    Select chromosomes based on their fitness probabilities
    without replacement.
    """
    # Select chromosomes based on their probabilities
    selected = choice(
        population,
        size=amount,
        replace=False,
        p=probabilities
    )

    # Return the selected chromosomes as a list
    return selected.tolist()


def rank_selection(population: list[str],
                   fitness_values: list[float],
                   amount: int) -> list[str]:
    """
    Select chromosomes based on their fitness rankings
    rather than their actual fitness values.
    """
    # Sort chromosomes from lowest to highest fitness
    sorted_indices = np.argsort(fitness_values)

    sorted_population = [
        population[i] for i in sorted_indices
    ]

    # Assign ranks from lowest to highest
    ranks = np.arange(1, len(population) + 1, dtype=float)

    # Give chromosomes with equal fitness the same average rank
    sorted_fitness = np.array(fitness_values)[sorted_indices]

    for fitness in np.unique(sorted_fitness):
        mask = sorted_fitness == fitness
        ranks[mask] = np.mean(ranks[mask])

    # Convert ranks into selection probabilities
    probabilities = ranks / np.sum(ranks)

    # Select chromosomes based on rank probabilities
    selected = choice(
        sorted_population,
        size=amount,
        replace=False,
        p=probabilities
    )

    return selected.tolist()