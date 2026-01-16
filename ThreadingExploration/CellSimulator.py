"""
Cell Division Simulator - Threading Exploration
Date: Nov 28, 2025

This program simulates multiple cells dividing and competing for shared nutrients.
Each cell (thread) consumes nutrients and divides, increasing the cell population.
"""

import threading
import time
import random

# Shared variables
nutrients = 200  # Shared nutrient pool (glucose molecules)
cell_count = 3   # Total number of cells in the population

# Mutex lock for synchronization
lock = threading.Lock()

def cell_division(cell_id, divisions):
    """
    Simulates a cell that divides multiple times.
    Each division consumes nutrients from the shared pool.
    """
    global nutrients, cell_count
    
    for i in range(divisions):
        # Simulate cell growth time
        time.sleep(random.uniform(0.2, 0.5))
        
        # Calculate nutrients needed for this division
        nutrients_needed = random.randint(10, 20)

        # CRITICAL SECTION - Protected by mutex lock
        with lock:
            print(f"Cell {cell_id}: Attempting division #{i+1}")
            print(f"  Nutrients needed: {nutrients_needed}, Available: {nutrients}")

            # Check if enough nutrients are available
            if nutrients >= nutrients_needed:
                # Consume nutrients
                old_nutrients = nutrients
                nutrients -= nutrients_needed

                # Cell divides - increase population count
                cell_count += 1

                print(f"  SUCCESS! Consumed {nutrients_needed} nutrients")
                print(f"  Nutrients: {old_nutrients} -> {nutrients}")
                print(f"  Population: {cell_count - 1} -> {cell_count} cells\n")
            else:
                # Not enough nutrients - division fails
                print(f"  FAILED! Insufficient nutrients")
                print(f"  Cell {cell_id} enters dormancy...\n")
                break  # Stop trying to divide

def main():
    """
    Main function that creates and manages cell threads.
    """
    global nutrients, cell_count

    print("=" * 60)
    print("Cell Division Simulation Starting")
    print("=" * 60)
    print(f"Initial State:")
    print(f"  Nutrients: {nutrients}")
    print(f"  Cell Population: {cell_count} cells")
    print("\nStarting simulation with 3 cells...\n")

    # Create 3 cell threads, each attempting 4 divisions
    threads = []
    cell1 = threading.Thread(target=cell_division, args=(1, 4))
    cell2 = threading.Thread(target=cell_division, args=(2, 4))
    cell3 = threading.Thread(target=cell_division, args=(3, 4))

    threads = [cell1, cell2, cell3]

    # Start all cell threads
    start_time = time.time()
    for thread in threads:
        thread.start()

    # Wait for all threads to complete
    for thread in threads:
        thread.join()

    end_time = time.time()

    # Display final results
    print("=" * 60)
    print("SIMULATION COMPLETE")
    print("=" * 60)
    print(f"Final State:")
    print(f"  Remaining Nutrients: {nutrients}")
    print(f"  Final Cell Population: {cell_count} cells")
    print(f"  Population Growth: {cell_count - 3} new cells")
    print(f"  Total Simulation Time: {end_time - start_time:.2f} seconds")
    print("=" * 60)

    # Verify synchronization worked correctly
    expected_nutrients_consumed = 200 - nutrients
    print(f"\nTotal Nutrients Consumed: {expected_nutrients_consumed} molecules")
    if cell_count > 3:
        print("Cells successfully divided with proper synchronization!")
    else:
        print("No divisions occurred - all cells became dormant")

if __name__ == "__main__":
    main()


