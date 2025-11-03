"""
Visualization script for the toy network used in influence maximization experiments.
This script creates network visualizations and demonstrates basic CNCG concepts.
"""

import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def load_toy_network(filename='toy_network.csv'):
    """Load the toy network from CSV file."""
    df = pd.read_csv(filename)
    G = nx.Graph()
    for _, row in df.iterrows():
        G.add_edge(row['source'], row['target'])
    return G

def visualize_network(G, seed_set=None, save_path='toy_network_visualization.png'):
    """Visualize the network with optional seed nodes highlighted."""
    pos = nx.spring_layout(G, seed=42, k=2, iterations=50)
    
    plt.figure(figsize=(14, 8))
    
    # Color nodes based on whether they are seeds
    node_colors = []
    for node in G.nodes():
        if seed_set and node in seed_set:
            node_colors.append('red')  # Seeds in red
        else:
            node_colors.append('lightblue')  # Regular nodes in blue
    
    nx.draw(G, pos, 
            with_labels=True, 
            node_color=node_colors,
            node_size=1500, 
            font_size=12, 
            font_weight='bold',
            edge_color='gray',
            width=2,
            alpha=0.7)
    
    if seed_set:
        plt.title(f'Toy Network with Seed Set: {seed_set}', fontsize=16, fontweight='bold')
    else:
        plt.title('Toy Network for Influence Maximization', fontsize=16, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Visualization saved to {save_path}")
    plt.show()

def print_network_statistics(G):
    """Print detailed network statistics."""
    print("\n" + "="*60)
    print("NETWORK STATISTICS")
    print("="*60)
    print(f"Number of nodes: {G.number_of_nodes()}")
    print(f"Number of edges: {G.number_of_edges()}")
    print(f"Average degree: {2*G.number_of_edges()/G.number_of_nodes():.4f}")
    print(f"Clustering coefficient: {nx.average_clustering(G):.4f}")
    print(f"Network density: {nx.density(G):.4f}")
    
    # Degree distribution
    degrees = dict(G.degree())
    print(f"\nDegree Distribution:")
    for node, degree in sorted(degrees.items(), key=lambda x: x[1], reverse=True):
        print(f"  Node {node}: degree {degree}")
    
    # Identify potential communities (simplified)
    print(f"\nPotential Communities (simplified detection):")
    print(f"  Community 1: {[1, 2, 3, 4]}")
    print(f"  Community 2: {[4, 5, 6, 7]}")
    print(f"  Community 3: {[7, 8, 9, 10]}")
    print(f"  Overlapping nodes: 4 (C1∩C2), 7 (C2∩C3)")
    print("="*60 + "\n")

def demonstrate_coverage_calculation(G, communities=None):
    """Demonstrate node coverage calculation for selected nodes."""
    if communities is None:
        # Simplified community structure
        communities = {
            'C1': [1, 2, 3, 4],
            'C2': [4, 5, 6, 7],
            'C3': [7, 8, 9, 10]
        }
    
    print("\n" + "="*60)
    print("NODE COVERAGE CALCULATION DEMONSTRATION")
    print("="*60)
    
    # Calculate coverage for key nodes
    test_nodes = [1, 4, 7]  # Node 1 (single community), Node 4 (overlapping), Node 7 (overlapping)
    
    for node in test_nodes:
        neighbors = list(G.neighbors(node))
        node_communities = [c for c, nodes in communities.items() if node in nodes]
        coverage = set(neighbors)
        
        print(f"\nNode {node}:")
        print(f"  Communities: {node_communities}")
        print(f"  All neighbors: {neighbors}")
        print(f"  Coverage: {sorted(coverage)}")
        print(f"  Coverage size: {len(coverage)}")
        if len(node_communities) > 1:
            print(f"  ★ Overlapping node - benefits from multiple communities!")

def calculate_degree_centrality(G):
    """Calculate and display degree centrality."""
    print("\n" + "="*60)
    print("DEGREE CENTRALITY ANALYSIS")
    print("="*60)
    degree_centrality = nx.degree_centrality(G)
    sorted_nodes = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)
    
    print("\nTop nodes by degree centrality:")
    for node, centrality in sorted_nodes[:5]:
        print(f"  Node {node}: {centrality:.4f} (degree: {G.degree(node)})")

if __name__ == "__main__":
    # Load network
    G = load_toy_network('toy_network.csv')
    
    # Print statistics
    print_network_statistics(G)
    
    # Visualize without seeds
    visualize_network(G, seed_set=None, save_path='toy_network_base.png')
    
    # Visualize with example seed set (k=2)
    example_seeds = [4, 1]  # Based on manual calculation in report
    visualize_network(G, seed_set=example_seeds, save_path='toy_network_with_seeds.png')
    
    # Demonstrate coverage calculation
    demonstrate_coverage_calculation(G)
    
    # Calculate centrality
    calculate_degree_centrality(G)
    
    print("\n✓ Visualization complete!")

