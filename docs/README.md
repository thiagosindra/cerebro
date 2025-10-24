# Cerebro

I created **Cerebro** in 2018 as a personal experiment to learn both **Python** and **neuroscience** at a deeper, mechanistic level.  
My goal was to build a simulation environment where neurons, synapses, and neurotransmitters could interact in biologically inspired ways — capturing how signals propagate, combine, and influence each other across small networks.

At the time, I was fascinated by how simple electrical and chemical rules could give rise to complex behavior when distributed through many local interactions.  
Cerebro was my way of translating that curiosity into code.

---

## Overview

Cerebro was built from scratch in Python, without relying on existing simulators.  
Even though it was never fully completed, the code outlines a framework for exploring how microscopic events can scale into distributed network dynamics.

This simulator implements a detailed model of biological neurons including:

- **Neuronal Components**: Soma (cell body), axons, dendrites, and axon terminals
- **Synaptic Transmission**: Neurotransmitter release, receptor binding, and reuptake
- **Electrical Activity**: Action potentials, postsynaptic potentials (PSPs), and voltage changes
- **Ion Dynamics**: Ion concentration gradients using the Goldman-Hodgkin-Katz equation
- **Network Formation**: Multi-layer neural networks with customizable connectivity

## Key Features

### 1. Biologically Accurate Modeling
- Implements the Goldman equation for calculating membrane potentials
- Simulates ion concentration gradients (Na+, K+, Cl-, Ca2+)
- Models neurotransmitter synthesis, storage in vesicles, and release
- Includes receptor dynamics with activation and deactivation timing

### 2. Action Potential Generation
- Threshold-based action potential triggering (-40 mV threshold)
- Resting potential of -70 mV
- Temporal and spatial summation of postsynaptic potentials
- Voltage dissipation over time

### 3. Synaptic Mechanisms
- Neurotransmitter release from docked vesicles
- Receptor binding and activation
- Synaptic cleft neurotransmitter removal
- Reuptake mechanisms for neurotransmitter recycling

### 4. Network Architecture
- Multi-layer neural network creation
- Customizable neuron populations per layer
- Configurable synaptic connections between layers
- Support for pyramidal neuron types

## Project Structure

```
cerebro/
├── neuron.py              # Main neuron class
├── soma.py                # Cell body (soma) implementation
├── axon.py                # Axon with action potential generation
├── axonterminal.py        # Axon terminal with vesicle management
├── dendrite.py            # Dendrite structure (postsynaptic)
├── synapse.py             # Synaptic connection and transmission
├── receptor.py            # Receptor types (ionotropic/metabotropic)
├── vesicle.py             # Synaptic vesicle structure
├── neurotransmitter.py    # Neurotransmitter class
├── potentialcontroller.py # Goldman equation and potential calculations
├── extracellularspace.py  # Extracellular space management
├── brain.py               # Network creation and main simulation
├── logger.py              # Logging utilities
├── timeutils.py           # Timing and threading utilities
├── neuron_chart.py        # Network visualization tools
└── docs/                  # Documentation directory
```

## Quick Start

### Creating a Simple Network

```python
import neuron
import logger

# Enable logging to see neuron activity
logger.output_log = True

# Create neurons
sensory_neuron = neuron.Neuron(layer=1)
motor_neuron = neuron.Neuron(layer=2)

# Form a synaptic connection
sensory_neuron.axon.form_synapse(motor_neuron.soma, None)

# Fire the sensory neuron
sensory_neuron.fire()
```

### Running the Pre-configured Network

The `brain.py` file includes a pre-configured 3-layer network:

```python
# Run the simulation
python brain.py

# Manually trigger neurons by pressing Enter
# The network will propagate signals through the layers
```

The default network has:
- Layer 1: 9 neurons (input layer)
- Layer 2: 5 neurons (hidden layer)
- Layer 3: 2 neurons (output layer)

## Core Concepts

### Neuron Class
Each neuron consists of:
- A unique ID
- A soma (cell body) that integrates signals
- An axon that generates action potentials
- Multiple axon terminals that form synapses
- Layer assignment for network organization

### Action Potential Mechanism
1. Postsynaptic potentials (PSPs) accumulate in the soma
2. When voltage reaches threshold (-40 mV), an action potential fires
3. The action potential propagates down the axon
4. All axon terminals release neurotransmitters at their synapses

### Synaptic Transmission
1. Action potential arrives at axon terminal
2. Docked vesicles release neurotransmitters into synaptic cleft
3. Neurotransmitters bind to postsynaptic receptors
4. Ion channels open, causing voltage change in postsynaptic cell
5. Neurotransmitters are removed and recycled via reuptake

### Temporal and Spatial Summation
- **Temporal Summation**: Multiple signals from the same synapse over time
- **Spatial Summation**: Simultaneous signals from multiple synapses
- Both contribute to reaching action potential threshold

## Biological Accuracy

### Ion Concentrations (at Resting Potential)
- K+ (Potassium): 148 mM inside / 5 mM outside
- Na+ (Sodium): 10 mM inside / 142 mM outside
- Cl- (Chloride): 4 mM inside / 103 mM outside
- Ca2+ (Calcium): 1 μM inside / 5 mM outside

### Vesicle Dynamics
- Total vesicles per terminal: 1000
- Maximum docked vesicles: 100
- Average neurotransmitters per vesicle: 1000
- Continuous synthesis and docking mechanism

### Receptor Dynamics
- Total receptors per synapse: 1000
- Ionotropic receptor type (fast synaptic transmission)
- Receptor clearing time: ~200 ms
- Neurotransmitter removal time: ~100 ms

## Future Enhancements

Based on the TODO.txt, planned features include:
1. Hebbian learning: Synaptic plasticity based on correlated activity
2. Receptor modulation: Dynamic receptor count changes
3. State persistence: Saving and loading network states
4. Spatial neuron positioning: 3D coordinates for realistic network topology

## Dependencies

- Python 2/3 compatible
- pandas (for network visualization)
- numpy (for numerical operations)
- networkx (for graph-based network representation)
- matplotlib (for visualization)

## Further Reading

For more detailed information, see:
- [Architecture Documentation](architecture.md) - Detailed system design
- [API Reference](api_reference.md) - Class and method documentation
- [Usage Examples](examples.md) - Code examples and use cases

## Contributing

This project was created as an educational tool to understand biological neural networks at a detailed level. Feel free to extend and modify the simulation for your own experiments.

## License

MIT License — feel free to explore or adapt for your own learning or research.

## Contact

If this project interests you, you can find more of my work and current research directions on my GitHub profile.

## Further Reading

For more detailed information, see:
- [Architecture Documentation](architecture.md) - Detailed system design
- [API Reference](api_reference.md) - Class and method documentation
- [Usage Examples](examples.md) - Code examples and use cases
