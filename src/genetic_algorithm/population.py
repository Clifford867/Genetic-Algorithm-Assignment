from .config import GAConfig
from .chromosome import generate_random_bit_string

def create_population(config: GAConfig) -> list[str]:
    """
    Use the population size defined in the configuration file to determine how many chromosome to generate.
    Use a function that is already defined in the chromosome file to generate a chromosome.
    Return a list of all of the generated chromosomes
    """
    # Create an empty list to store chromosomes
    population = []

    # Generate chromosomes based on the population size
    for i in range(config.population_size):
        chromosome = generate_random_bit_string(config)
        population.append(chromosome)

    # Return the generated population
    return population
