# Multi-Objective Optimization of Reinforced Concrete Frames (BIM – Python)

This repository contains a structural optimization framework developed in Python to minimize both the **material cost** and **embodied carbon ($\text{CO}_2$)** of 2D reinforced concrete frames. 

The tool combines a custom **Finite Element Method (FEM)** matrix solver with the **NSGA-II** multi-objective genetic algorithm, strictly enforcing Russian structural design standards (**СП 63.13330** and **СП 20.13330**). Future updates will integrate automated data exchange with **BIM models** (Revit / KOMPAS-3D) to streamline structural sizing.

## Project Structure
* `geometry.py` — Node coordinates, element connectivity, and material properties.
* `solver.py` — 2D frame stiffness matrices and linear equation solver (`NumPy`).
* `norms_sp.py` — Load combinations (СП 20.13330) and RC section verification (СП 63.13330).
* `optimizer.py` — Multi-objective genetic algorithm setup (`pymoo` / NSGA-II).
* `main.py` — Execution script and Pareto front visualization (`Matplotlib`).
