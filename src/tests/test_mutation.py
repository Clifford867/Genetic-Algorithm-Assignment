from genetic_algorithm.mutation import mutation
from genetic_algorithm.config import GAConfig


# Test when mutation does not occur
def test_no_mutation():
    config = GAConfig(mutation_rate=0.0)
    chromosome = "11111111"

    result = mutation(chromosome, config)

    assert result == chromosome


# Test when mutation must occur
def test_full_mutation():
    config = GAConfig(mutation_rate=1.0)
    chromosome = "11111111"

    result = mutation(chromosome, config)

    assert result.count("0") == 1
    assert result.count("1") == 7


# Test whether chromosome length is preserved
def test_mutation_length():
    config = GAConfig(mutation_rate=1.0)
    chromosome = "11111111"

    result = mutation(chromosome, config)

    assert len(result) == len(chromosome)