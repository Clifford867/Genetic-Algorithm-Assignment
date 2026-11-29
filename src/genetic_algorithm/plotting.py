import matplotlib.pyplot as plt
from .config import GAConfig


def plot(best_fit: list[float], avg_fit: list[float], config: GAConfig):

    x = [i + 1 for i in range(config.generations)]

    plt.figure()

    plt.plot(x, best_fit, color="red", label="Best Fit")
    plt.plot(x, avg_fit, color="blue", label="Average Fit")

    plt.xlabel("Generations")
    plt.ylabel("Fitness")

    plt.title(
        f"GA with {config.selection_method} selection\n"
        f"Population={config.population_size}, "
        f"Crossover={config.crossover_rate}, "
        f"Mutation={config.mutation_rate}"
    )

    plt.legend()
    plt.tight_layout()

    plt.savefig(
        f"Generation_{config.generations}_"
        f"pop_{config.population_size}_"
        f"bits_{config.bit_length}_"
        f"cross_{config.crossover_rate}_"
        f"mutate_{config.mutation_rate}_"
        f"{config.selection_method}_"
        f"seed_{config.seed}.png"
    )

    plt.close()