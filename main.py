from src.genetic_algorithm.config import GAConfig
from src.genetic_algorithm.algorithm import genetic_algorithm
from src.genetic_algorithm.plotting import plot


def main():
    population_sizes = [6, 20, 60]
    generations = [50, 100]
    crossover_rates = [0.3, 0.6, 0.9]
    mutation_rates = [0.001, 0.01]

    experiment = 0

    for pop_size in population_sizes:
        for gen in generations:
            for cross_rate in crossover_rates:
                for mut_rate in mutation_rates:

                    config = GAConfig(
                        population_size=pop_size,
                        generations=gen,
                        crossover_rate=cross_rate,
                        mutation_rate=mut_rate
                    )

                    population, best_fitness, avg_fitness = genetic_algorithm(config)

                    plot(best_fitness, avg_fitness, config)

                    experiment += 1

                    print(f"Experiment {experiment}/36")
                    print(f"Population: {pop_size}, Generations: {gen}, Crossover: {cross_rate}, Mutation: {mut_rate}")
                    print(f"Highest Fitness: {max(best_fitness):.4f}")
                    print(f"Final Best Fitness: {best_fitness[-1]:.4f}")
                    print(f"Final Average Fitness: {avg_fitness[-1]:.4f}")
                    print("-" * 60)


def compare_selection():

    selection_methods = ["roulette", "rank"]

    for method in selection_methods:

        # Use the same configuration for both methods
        config = GAConfig(
            population_size=60,
            bit_length=8,
            generations=100,
            crossover_rate=0.9,
            mutation_rate=0.01,
            seed=42,
            selection_method=method
        )

        # Run the genetic algorithm
        population, best_fitness, avg_fitness = genetic_algorithm(config)

        # Generate fitness plot
        plot(best_fitness, avg_fitness, config)

        # Report performance
        print(f"Selection Method: {method}")
        print(f"Initial Best Fitness: {best_fitness[0]:.4f}")
        print(f"Initial Average Fitness: {avg_fitness[0]:.4f}")
        print(f"Highest Fitness: {max(best_fitness):.4f}")
        print(f"Final Best Fitness: {best_fitness[-1]:.4f}")
        print(f"Final Average Fitness: {avg_fitness[-1]:.4f}")
        print("-" * 60)


if __name__ == "__main__":
    main()
    compare_selection()