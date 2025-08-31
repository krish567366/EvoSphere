# EvoSphere Examples

This directory contains example configurations and use cases for the EvoSphere evolutionary bio-compiler system.

## Quick Start Examples

### 1. Complete System Demo
```bash
# Run all six patent innovations
python main.py --all-components --input-data examples/demo_input.json --verbose
```

### 2. CLI Commands
```bash
# Initialize system
evosphere initialize --all-components

# Run evolution
evosphere evolve -i examples/demo_input.json -s 1000 --use-quantum --use-graph

# Compile bio-code
evosphere compile -b "evolve protein stability" -f python -O 2

# Design pathway
evosphere design -t metabolic -e 0.8 --use-irl

# Process data
evosphere assimilate -d examples/demo_input.json -t genomic --use-fusion

# Cross-scale coupling
evosphere couple -s molecular -s population --enable-feedback --enable-emergence

# System status
evosphere status --detailed
```

### 3. API Server
```bash
# Start server with all components
evosphere-server --enable-all --host 0.0.0.0 --port 8080

# Access API documentation
# http://localhost:8080/docs
```

### 4. Python API
```python
from evosphere import (
    EvoSphere, HQESE, MRAEG, EvoByte, 
    SEPD, EDAL, CECE
)

# Initialize system
engine = EvoSphere()

# Run quantum-enhanced evolution
quantum_engine = HQESE(num_qubits=10)
results = quantum_engine.run_quantum_evolution()

# Compile bio-code
compiler = EvoByte()
compiled = compiler.compile_bio_code("evolve enzyme activity")

# Design pathways
designer = SEPD()
pathway = designer.design_pathway("metabolic")

# Process data
edal = EDAL()
processed = edal.process_biological_data(observations)

# Cross-scale coupling
cece = CECE(scales=['molecular', 'organismal'])
coupled = cece.evolve_coupled_system()
```

## File Descriptions

- `demo_input.json` - Complete system demonstration configuration
- `bio_code_examples/` - Sample bio-code for compilation
- `pathway_designs/` - Example pathway design configurations  
- `data_samples/` - Sample biological datasets
- `coupling_configs/` - Cross-scale coupling configurations

## Patent Innovations

Each example demonstrates one or more of the six patent-pending innovations:

1. **HQESE** - Quantum-enhanced evolution
2. **MRAEG** - Adaptive graph networks  
3. **EvoByte** - Bio-code compilation
4. **SEPD** - Pathway design
5. **EDAL** - Data assimilation
6. **CECE** - Cross-scale coupling

## Getting Started

1. Install EvoSphere: `pip install -e .`
2. Run examples: `python main.py --help`
3. Start CLI: `evosphere --help`
4. Launch API: `evosphere-server --help`

---
**Patent Pending** - Krishna Bajpai and Vedanshi Gupta (2024)
