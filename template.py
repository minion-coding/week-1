import numpy as np
import matplotlib.pyplot as plt
import time

# ------------------------
# Problem Definition
# ------------------------
def sphere_function(x):
    """Sphere benchmark function: f(x) = sum(x_i^2). Min at 0."""
    return np.sum(x**2)

# You can change this to any function you want to optimize
objective_function = sphere_function

# Search space boundaries
bounds = [(-5, 5), (-5, 5)]  # 2D problem

# ------------------------
# Utility Functions
# ------------------------
def random_solution(bounds):
    """Generate a random solution within given bounds."""
    return np.array([np.random.uniform(low, high) for (low, high) in bounds])

def evaluate_solution(solution):
    """Evaluate a solution using the objective function."""
    return objective_function(solution)

# ------------------------
# Example Algorithm: Random Search
# ------------------------
def random_search(max_iterations=100):
    best_solution = None
    best_score = float('inf')
    history = []

    for i in range(max_iterations):
        candidate = random_solution(bounds)
        score = evaluate_solution(candidate)

        if score < best_score:
            best_solution, best_score = candidate, score

        history.append(best_score)

    return best_solution, best_score, history

# ------------------------
# Experiment Runner
# ------------------------
def run_experiment(algorithm_func, **kwargs):
    start_time = time.time()
    best_solution, best_score, history = algorithm_func(**kwargs)
    elapsed_time = time.time() - start_time

    print(f"Best solution: {best_solution}")
    print(f"Best score: {best_score}")
    print(f"Time taken: {elapsed_time:.4f} seconds")

    # Plot convergence
    plt.plot(history)
    plt.xlabel("Iteration")
    plt.ylabel("Best Score")
    plt.title(f"{algorithm_func.__name__} Convergence")
    plt.grid(True)
    plt.show()

# ------------------------
# Main Entry Point
# ------------------------
if __name__ == "__main__":
    # Example run with Random Search
    run_experiment(random_search, max_iterations=200)
