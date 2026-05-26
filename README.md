#Markov Decision Process (MDP) Solver using Value Iteration

##Project Overview

This repository features a complete, from-scratch Python implementation of a **Markov Decision Process (MDP)** solved via the **Value Iteration algorithm**. Developed as a structured laboratory task, this project models an autonomous agent navigating a dynamic **5x5 Grid World environment** filled with target goals, hazardous traps, and step-cost penalties. 

The primary objective is to compute an mathematically optimal navigation policy that maximizes long-term cumulative rewards while dynamically avoiding hazards based on adjustable environmental horizons.

---

##Introduction to MDP

A **Markov Decision Process (MDP)** is a foundational mathematical framework used in **Reinforcement Learning (RL)** to formalize discrete-time stochastic control processes where an agent interacts iteratively with a stateful environment.

Mathematically, an MDP is defined as:

$$MDP = (S, A, P, R, \gamma)$$

### Core Concepts:

* **$S$ (Set of States):** Represents every possible configuration, situation, or distinct coordinate position the agent can occupy within the environment.
* **$A$ (Set of Actions):** The complete set of moves or decisions available to the agent from any given state.
* **$P$ (Transition Probability):** The probability distribution of transitioning into a new state $s'$ given the agent's current state $s$ and chosen action $a$. This implementation utilizes a deterministic environment.
* **$R$ (Reward Function):** The immediate scalar feedback returned by the environment after a transition, driving reinforcement behaviors.
* **$\gamma$ (Discount Factor):** A scalar coefficient between $0$ and $1$ determining the present value of future rewards. 
    * A value **closer to 0** makes the agent **myopic (short-sighted)**, prioritizing immediate feedback.
    * A value **closer to 1** makes the agent **far-sighted**, recognizing long-term gains.

##What is Implemented in this Lab

This project breaks down the full Reinforcement Learning workflow into concrete modular blocks inside `Model_Training.py`:

### 5x5 Grid World Environment Setup
* Engineered a custom discrete grid coordinate space containing localized **rewards (+10)** for the terminal target state, **heavy penalties (-10)** for distinct hazard traps, and **step-costs (-1)** to prevent infinite looping.
* Integrated a visual rendering suite using `matplotlib` to dynamically print out color-mapped grids of the environment layout.

### The Value Iteration Loop
* Implemented the **Bellman Optimality Equation** from scratch using dynamic programming.
* The algorithm iteratively refines state values ($V(s)$) by looking ahead at all possible immediate actions and choosing the path of maximum expected return until the value grid converges.

### Policy Extraction & Vector Field Visualization
* Developed a policy extraction engine to derive the absolute best deterministic actions ($\pi^*$) directly from the finalized value function map.
* Built a custom **arrow vector visualization script** that overlays navigation paths directly onto the grid, clearly showing the agent's calculated optimal trajectory avoiding the traps.
