"""
Simplified demonstration of the CNCG (Community structure and Node Coverage Gain) 
algorithm for influence maximization.

This is a simplified version for educational purposes.
"""

import networkx as nx
import numpy as np
from collections import defaultdict
from typing import Set, List, Dict, Tuple

class SimplifiedCNCG:
    """
    Simplified implementation of CNCG algorithm for influence maximization.
    """
    
    def __init__(self, graph: nx.Graph, impact_factor: float = 2.0):
        self.G = graph
        self.sigma = impact_factor
        self.communities = []
        self.node_mass = {}
        self.topological_potential = {}
        
    def compute_node_mass(self, damping_factor: float = 0.85, max_iter: int = 100):
        """
        Compute node mass using PageRank algorithm.
        
        Formula: m(v) = dp * Σ[m(u)/|N(u)|] + (1-dp)
        
        Args:
            damping_factor: PageRank damping factor (default 0.85)
            max_iter: Maximum iterations
        """
        n = self.G.number_of_nodes()
        self.node_mass = {node: 1.0/n for node in self.G.nodes()}
        
        for _ in range(max_iter):
            new_mass = {}
            for node in self.G.nodes():
                neighbors = list(self.G.neighbors(node))
                if len(neighbors) > 0:
                    neighbor_contribution = sum(
                        self.node_mass[nbr] / self.G.degree(nbr) 
                        for nbr in neighbors
                    )
                    new_mass[node] = damping_factor * neighbor_contribution + (1 - damping_factor)
                else:
                    new_mass[node] = (1 - damping_factor)
            self.node_mass = new_mass
        
        return self.node_mass
    
    def compute_topological_potential(self):
        """
        Compute topological potential for each node.
        
        Formula: φ(v) = Σ[m(u) * exp(-(h_vu/σ)²)]
        
        where:
        - m(u) is the mass of node u
        - h_vu is the shortest path length between v and u
        - σ is the impact factor
        """
        self.topological_potential = {}
        
        # Compute shortest paths (simplified - using BFS for small graphs)
        shortest_paths = dict(nx.all_pairs_shortest_path_length(self.G))
        
        max_hop = int(np.floor(3 * self.sigma / np.sqrt(2)))
        
        for node in self.G.nodes():
            potential = 0.0
            for other_node in self.G.nodes():
                if other_node in shortest_paths[node]:
                    hops = shortest_paths[node][other_node]
                    if hops <= max_hop:
                        potential += self.node_mass[other_node] * np.exp(-(hops / self.sigma) ** 2)
            self.topological_potential[node] = potential
        
        return self.topological_potential
    
    def detect_communities_simple(self):
        """
        Simplified community detection based on topological potential peaks.
        In practice, this uses more sophisticated peak-valley analysis.
        """
        # For demonstration, use a simple modularity-based approach
        # In the actual paper, this uses peak-valley analysis of topological potential
        communities_list = list(nx.community.greedy_modularity_communities(self.G))
        self.communities = [list(comm) for comm in communities_list]
        
        # Identify overlapping nodes
        node_to_communities = defaultdict(list)
        for i, comm in enumerate(self.communities):
            for node in comm:
                node_to_communities[node].append(i)
        
        overlapping_nodes = {node: comms for node, comms in node_to_communities.items() 
                           if len(comms) > 1}
        
        return self.communities, overlapping_nodes
    
    def compute_node_coverage(self, node: int, communities: List[List[int]]) -> Set[int]:
        """
        Compute coverage of a single node.
        
        Formula: Cover(v) = ∪_{v∈Ci} Ni(v)
        
        where Ni(v) are neighbors of v that belong to community Ci.
        """
        coverage = set()
        node_communities = [i for i, comm in enumerate(communities) if node in comm]
        
        neighbors = list(self.G.neighbors(node))
        
        for neighbor in neighbors:
            # Check if neighbor belongs to any of node's communities
            for comm_idx in node_communities:
                if neighbor in communities[comm_idx]:
                    coverage.add(neighbor)
                    break
        
        return coverage
    
    def compute_coverage_gain(self, node: int, seed_set: Set[int], 
                              communities: List[List[int]]) -> int:
        """
        Compute coverage gain of adding node to seed set.
        
        Formula: Gain(v) = |Cover(S) ∪ Cover(v) ∩ S̄| - |Cover(S)|
        """
        if node in seed_set:
            return 0
        
        # Current seed set coverage
        current_coverage = set()
        for seed in seed_set:
            seed_coverage = self.compute_node_coverage(seed, communities)
            current_coverage.update(seed_coverage)
        
        # New node coverage
        node_coverage = self.compute_node_coverage(node, communities)
        
        # Non-seed nodes
        non_seeds = set(self.G.nodes()) - seed_set
        
        # Calculate gain
        new_coverage = (current_coverage | node_coverage) & non_seeds
        gain = len(new_coverage) - len(current_coverage & non_seeds)
        
        return max(0, gain)
    
    def select_seeds(self, k: int) -> List[int]:
        """
        Select k seed nodes using CNCG algorithm.
        
        Returns:
            List of k seed node IDs
        """
        # Step 1: Compute node mass
        self.compute_node_mass()
        
        # Step 2: Compute topological potential
        self.compute_topological_potential()
        
        # Step 3: Detect communities
        communities, overlapping_nodes = self.detect_communities_simple()
        
        print(f"Detected {len(communities)} communities")
        print(f"Overlapping nodes: {list(overlapping_nodes.keys())}")
        
        # Step 4: Initialize seed set and candidate set
        seed_set = set()
        candidates = {}  # Store max gain node for each community
        
        # Initialize: find max gain node in each community
        for comm_idx, comm in enumerate(communities):
            max_gain = -1
            max_node = None
            for node in comm:
                gain = self.compute_coverage_gain(node, seed_set, communities)
                if gain > max_gain:
                    max_gain = gain
                    max_node = node
            if max_node is not None:
                candidates[comm_idx] = (max_node, max_gain)
        
        # Step 5: Iteratively select k seeds
        for iteration in range(k):
            if not candidates:
                break
            
            # Step 1: Find node with maximum gain
            max_gain = max(candidates.values(), key=lambda x: x[1])[1]
            candidates_with_max_gain = [(comm_idx, node, gain) 
                                       for comm_idx, (node, gain) in candidates.items() 
                                       if gain == max_gain]
            
            selected_node = None
            selected_comm = None
            
            if len(candidates_with_max_gain) == 1:
                # Single candidate
                selected_comm, selected_node, _ = candidates_with_max_gain[0]
            else:
                # Multiple candidates - apply tie-breaking
                # Step 2: Prefer community without seeds
                comms_without_seeds = [(cid, n, g) for cid, n, g in candidates_with_max_gain
                                      if not any(n in communities[cid] for s in seed_set)]
                
                if comms_without_seeds:
                    # Select from community without seeds
                    # Step 3: Prefer largest community
                    selected_comm, selected_node, _ = max(comms_without_seeds, 
                                                          key=lambda x: len(communities[x[0]]))
                else:
                    # All communities have seeds - prefer largest
                    selected_comm, selected_node, _ = max(candidates_with_max_gain,
                                                          key=lambda x: len(communities[x[0]]))
            
            # Add to seed set
            seed_set.add(selected_node)
            print(f"Iteration {iteration + 1}: Selected node {selected_node} (gain: {max_gain})")
            
            # Update candidates for affected communities
            node_communities = [i for i, comm in enumerate(communities) 
                              if selected_node in comm]
            
            for comm_idx in node_communities:
                max_gain = -1
                max_node = None
                for node in communities[comm_idx]:
                    if node not in seed_set:
                        gain = self.compute_coverage_gain(node, seed_set, communities)
                        if gain > max_gain:
                            max_gain = gain
                            max_node = node
                
                if max_node is not None:
                    candidates[comm_idx] = (max_node, max_gain)
                else:
                    candidates.pop(comm_idx, None)
        
        return list(seed_set)


def main():
    """Demo of CNCG algorithm on a small graph."""
    # Create a simple graph for demonstration
    G = nx.karate_club_graph()  # Classic small network
    
    # Alternative: load toy network
    try:
        import pandas as pd
        df = pd.read_csv('toy_network.csv')
        G = nx.Graph()
        for _, row in df.iterrows():
            G.add_edge(row['source'], row['target'])
        print("Loaded toy network from CSV")
    except FileNotFoundError:
        print("Using Karate Club graph (toy_network.csv not found)")
    
    print(f"\nNetwork: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
    
    # Run CNCG
    cncg = SimplifiedCNCG(G, impact_factor=2.0)
    seeds = cncg.select_seeds(k=5)
    
    print(f"\nSelected seed nodes: {seeds}")
    print(f"Algorithm completed successfully!")


if __name__ == "__main__":
    main()

