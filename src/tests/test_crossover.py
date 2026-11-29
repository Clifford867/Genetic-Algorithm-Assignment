from genetic_algorithm.crossover import crossover
from genetic_algorithm.config import GAConfig

def test_no_crossover():
    config = GAConfig(crossover_rate=0.0)
    parent1 = "11111111"
    parent2 = "00000000"

    child1, child2 = crossover(parent1, parent2, config)

    assert child1 == parent1
    assert child2 == parent2

# Test when crossover must occur
def test_full_crossover():
    config = GAConfig(crossover_rate=1.0)
    parent1 = "11111111"
    parent2 = "00000000"

    child1, child2 = crossover(parent1, parent2, config)

    assert "0" in child1 and "1" in child1
    assert "0" in child2 and "1" in child2


# Test whether chromosome lengths are preserved
def test_crossover_length():
    config = GAConfig(crossover_rate=1.0)
    parent1 = "11111111"
    parent2 = "00000000"

    child1, child2 = crossover(parent1, parent2, config)

    assert len(child1) == len(parent1)
    assert len(child2) == len(parent2)