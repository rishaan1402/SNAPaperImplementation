# Influence Maximization in Social Networks using CNCG Algorithm

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

This project implements and extends the **Community structure and Node Coverage Gain (CNCG)** algorithm for influence maximization in social networks, based on the research paper:

> **"Influence maximization in social graphs based on community structure and node coverage gain"**  
> Authors: Zhixiao Wang, Chengcheng Sun, Jingke Xi, Xiaocui Li  
> Journal: Future Generation Computer Systems, Volume 118, 2021  
> DOI: [10.1016/j.future.2021.01.025](https://doi.org/10.1016/j.future.2021.01.025)

## 📋 Overview

The CNCG algorithm addresses the influence maximization problem by:
- Detecting overlapping community structures using topological potential field analysis
- Evaluating node influence using coverage gain metrics within local communities
- Selecting optimal seed nodes through a three-tier selection strategy

## 🚀 Features

- **Overlapping Community Detection**: Identifies communities with overlapping nodes that bridge different communities
- **Node Coverage Gain Evaluation**: Measures marginal influence spread benefit when adding nodes to seed set
- **Parameter-Free Selection**: Eliminates need for manual tuning of community weights or thresholds
- **Efficient Computation**: Reduces complexity compared to greedy Monte Carlo-based methods

## 📁 Project Structure

```
SNA/
├── Mini_Project_Report.md       # Complete academic project report
├── cncg_algorithm_demo.py      # Simplified CNCG algorithm implementation
├── visualize_toy_network.py     # Network visualization and analysis script
├── toy_network.csv              # Synthetic toy network dataset
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🛠️ Installation

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/influence-maximization-cncg.git
cd influence-maximization-cncg
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Visualize Toy Network

Generate network visualizations and statistics:
```bash
python visualize_toy_network.py
```

This will create:
- Network statistics and analysis
- `toy_network_base.png` - Base network visualization
- `toy_network_with_seeds.png` - Network with selected seed nodes

### Run CNCG Algorithm Demo

Execute the simplified CNCG algorithm on the toy network:
```bash
python cncg_algorithm_demo.py
```

The algorithm will:
- Detect communities in the network
- Calculate node coverage gains
- Select k seed nodes (default: k=5)

## 📊 Dataset

### Toy Network

The project includes a synthetic toy network (`toy_network.csv`) with:
- **10 nodes**, **17 edges**
- **3 communities** with overlapping nodes (nodes 4 and 7)
- Format: CSV edge list (source, target)

### Benchmark Datasets

The report includes results on benchmark datasets:
- **NetScience**: Co-authorship network (1,589 nodes)
- **CaGrQc**: arXiv collaboration network (5,242 nodes)
- **NetHept**: High Energy Physics collaboration (15,233 nodes)

Dataset URLs are provided in the project report.

## 🔬 Algorithm Details

### Core Concepts

1. **Topological Potential Field**: Models node interactions using Gaussian decay functions
   ```
   φ(v) = Σ[m(u) * exp(-(h_vu/σ)²)]
   ```

2. **Node Coverage Gain**: Measures marginal benefit of adding a node
   ```
   Gain(v) = |Cover(S) ∪ Cover(v) ∩ S̄| - |Cover(S)|
   ```

3. **Community Detection**: Uses peak-valley analysis of topological potential

### Key Advantages

- ✅ Handles overlapping nodes naturally
- ✅ Avoids rich-club phenomenon
- ✅ Parameter-free operation
- ✅ Scalable to large networks

## 📈 Results

Experimental results demonstrate:
- **Competitive performance** with CELF++ while being 5-6× faster
- **Improved influence spread** compared to degree-based and community-based baselines
- **Stable performance** across different network structures and sizes

See `Mini_Project_Report.md` for detailed experimental results and analysis.

## 📝 Report

The complete academic project report (`Mini_Project_Report.md`) includes:
- Detailed methodology with flow diagrams
- Mathematical formulations and justifications
- Experimental setup and results
- Benchmark dataset comparisons
- Limitations and future enhancements

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Base paper authors: Zhixiao Wang, Chengcheng Sun, Jingke Xi, Xiaocui Li
- NetworkX library for graph operations
- Stanford SNAP and KONECT for benchmark datasets

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

**Note**: This is an academic project implementation. For production use, consider additional optimizations and testing.

