# HPC Optimization - Cache Locality

## Overview
This project demonstrates a fundamental optimization technique used in High-Performance Computing (HPC) called **cache locality**. The goal is to show how memory access patterns impact performance.

## Problem
Inefficient memory access can increase execution time due to poor CPU cache utilization. This is a common issue identified in HPC systems.

## Approach
Two different traversal techniques were implemented:

- **Column-wise traversal (inefficient)**  
  Accesses non-contiguous memory locations, causing more cache misses.

- **Row-wise traversal (optimized)**  
  Accesses contiguous memory, improving cache utilization.

## Implementation
The solution is implemented in Python using NumPy to create a large 2D matrix and measure execution time for both approaches.

## Results
Row-wise traversal consistently performs faster than column-wise traversal due to better memory access patterns.

Example output:
