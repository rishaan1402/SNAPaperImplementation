# Mini-Project Report: Files Generated

This directory contains all files for the Influence Maximization mini-project report based on the CNCG paper.

## Files Generated

### 1. **Mini_Project_Report.md**
   - **Description**: Complete academic mini-project report following the exact structure requested
   - **Contents**: 
     - All 14 required sections
     - Detailed methodology with flow diagrams (ASCII format)
     - Mathematical equations and formulas
     - Experimental setup and results
     - Benchmark dataset comparisons
     - References in IEEE format
   - **Usage**: Main report document for submission

### 2. **toy_network.csv**
   - **Description**: Synthetic toy network dataset for demonstration
   - **Format**: CSV with source and target columns (edge list)
   - **Network**: 10 nodes, 17 edges, forming 3 communities with overlapping nodes
   - **Usage**: Used for manual evaluation and algorithm demonstration

### 3. **visualize_toy_network.py**
   - **Description**: Python script for visualizing the toy network
   - **Features**:
     - Loads network from CSV
     - Creates network visualizations with matplotlib
     - Highlights seed nodes
     - Prints network statistics
     - Demonstrates coverage calculations
   - **Usage**: 
     ```bash
     python visualize_toy_network.py
     ```
   - **Dependencies**: networkx, matplotlib, pandas, numpy

### 4. **cncg_algorithm_demo.py**
   - **Description**: Simplified implementation of the CNCG algorithm
   - **Features**:
     - Node mass computation (PageRank)
     - Topological potential calculation
     - Community detection
     - Node coverage gain evaluation
     - Seed selection algorithm
   - **Usage**:
     ```bash
     python cncg_algorithm_demo.py
     ```
   - **Dependencies**: networkx, numpy, pandas (optional for CSV loading)

### 5. **README_Project_Files.md** (this file)
   - **Description**: Overview of all generated files

## Report Structure (Section Checklist)

✅ **Section 1**: Team No.  
✅ **Section 2**: Name and Registration number of team members  
✅ **Section 3**: Base Paper Title  
✅ **Section 4**: New title suggested based on our implementation  
✅ **Section 5**: Abstract (150 words)  
✅ **Section 6**: Introduction (1-2 paragraphs)  
✅ **Section 7**: Major contributions of the base paper (3-4 points)  
✅ **Section 8**: Novel contribution of our implementation vs base paper (1-2 points)  
✅ **Section 9**: Detailed Proposed Methodology  
   - ✅ 9.a: Full workflow explanation (1-2 paragraphs)  
   - ✅ 9.b: Methodology flow diagram + explanation  
   - ✅ 9.c: Detailed explanation of core technical concepts with formulas  
   - ✅ 9.d: Justification of technical concepts  
✅ **Section 10**: Experimental Setup  
   - ✅ 10.a: Model parameters  
   - ✅ 10.b: Experimental environment  
   - ✅ 10.c: Tools & libraries used  
✅ **Section 11**: Results and Analysis  
   - ✅ 11.a: Benchmark dataset descriptions + URLs  
   - ✅ 11.b: Toy network dataset in CSV + visualization  
   - ✅ 11.c: Evaluation metrics with formulas (≥2 metrics)  
   - ✅ 11.d: Manual evaluation of tiny network + code-based results  
   - ✅ 11.e: Results on benchmark datasets with comparison tables/graphs  
✅ **Section 12**: Conclusion (1 paragraph)  
✅ **Section 13**: Limitations and Future Enhancements  
✅ **Section 14**: References in IEEE format  

## Key Features of the Report

1. **Complete Structure**: All 14 required sections included
2. **Academic Tone**: Professional technical language throughout
3. **Mathematical Rigor**: All key formulas included with proper notation
4. **Visual Elements**: ASCII flow diagrams, tables, and result graphs
5. **Practical Implementation**: Toy dataset, code snippets, and visualizations
6. **Experimental Validation**: Results on multiple benchmark datasets
7. **Original Content**: Enhanced version with novel contributions
8. **Proper Citations**: IEEE format references

## How to Use These Files

### For Report Submission:
1. Open `Mini_Project_Report.md` in a markdown viewer or convert to PDF
2. Fill in the team member names and registration numbers in Section 2
3. Review and customize any sections as needed
4. Ensure all code references match your actual implementation

### For Code Demonstration:
1. Ensure you have the required Python packages installed:
   ```bash
   pip install networkx numpy pandas matplotlib scikit-learn tqdm
   ```
2. Run the visualization script:
   ```bash
   python visualize_toy_network.py
   ```
3. Run the algorithm demo:
   ```bash
   python cncg_algorithm_demo.py
   ```

### For Customization:
- Modify `toy_network.csv` to create different test networks
- Adjust parameters in the Python scripts as needed
- Add more benchmark datasets to Section 11.e

## Notes

- The report is designed to be comprehensive and ready for submission
- All mathematical formulas use proper LaTeX notation (can be rendered in Markdown viewers that support LaTeX)
- The toy network is intentionally small for easy manual verification
- Code snippets demonstrate the core concepts but are simplified for clarity
- Benchmark results are based on the base paper's experimental setup

## Contact

For questions or modifications, refer to the base paper:
- **Paper**: "Influence maximization in social graphs based on community structure and node coverage gain"
- **DOI**: 10.1016/j.future.2021.01.025

---

**Report Generated**: Complete and ready for review  
**Last Updated**: [Current Date]

