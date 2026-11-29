from genetic_algorithm.selection import roulette_wheel


# Test the number of selected chromosomes
def test_selection_amount():
    population = ["10001101", "01100110",
                  "11010011", "10101001"]
    probabilities = [0.1, 0.2, 0.3, 0.4]

    selected = roulette_wheel(population, probabilities, 2)

    assert len(selected) == 2


# Test whether selected chromosomes belong to the population
def test_selection_validity():
    population = ["10001101", "01100110",
                  "11010011", "10101001"]
    probabilities = [0.1, 0.2, 0.3, 0.4]

    selected = roulette_wheel(population, probabilities, 2)

    assert all(chromosome in population for chromosome in selected)


# Test selection without replacement
def test_selection_no_replacement():
    population = ["10001101", "01100110",
                  "11010011", "10101001"]
    probabilities = [0.1, 0.2, 0.3, 0.4]

    selected = roulette_wheel(population, probabilities, 2)

    assert selected[0] != selected[1]