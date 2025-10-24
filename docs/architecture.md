# Cerebro Architecture Documentation

## System Overview

Cerebro is designed with a modular architecture that mirrors the biological structure of real neurons. Each component is implemented as a separate class, allowing for clear separation of concerns and biological accuracy.

## Architecture Diagram

```
Brain (Network)
    │
    ├── Neuron (Layer 1)
    │   ├── Soma
    │   │   └── PotentialController
    │   └── Axon
    │       └── AxonTerminal(s)
    │           ├── Vesicle Management
    │           └── Synapse
    │               ├── Receptor Binding
    │               └── Postsynaptic Connection
    │                   └── Next Neuron's Soma
    │
    └── ExtraCellularSpace
```

## Core Components

### 1. Neuron (neuron.py)

The main cell class that represents a complete neuron.

**Attributes:**
- `id`: Unique random identifier (1-100000)
- `type`: Neuron type (default: "pyramidal")
- `soma`: Reference to the cell body
- `axon`: Reference to the axon structure
- `layer`: Network layer assignment

**Key Methods:**
- `__init__(layer)`: Creates neuron with soma and axon
- `develop_connection()`: Initiates axon growth to form synapses
- `fire()`: Triggers an action potential

**Location:** neuron.py:8-26

### 2. Soma (soma.py)

Represents the cell body that integrates incoming signals.

**Attributes:**
- `voltage_change`: Accumulated voltage from postsynaptic potentials
- `parent_neuron`: Reference to the parent neuron

**Key Methods:**
- `apply_voltage_change(voltage_change)`: Adds incoming voltage and checks for action potential
- `dissipate_potential(voltage_to_dissipate)`: Schedules voltage dissipation over time
- `reduce_voltage_change(voltage, interval)`: Reduces accumulated voltage after timer

**Biological Process:**
1. Receives voltage changes from synapses
2. Accumulates changes (spatial/temporal summation)
3. Passes total voltage to axon for threshold checking
4. Dissipates voltage over time (exponential decay)

**Location:** soma.py:9-32

### 3. Axon (axon.py)

Represents the axon that propagates action potentials.

**Attributes:**
- `axon_terminals`: List of axon terminals (each can form a synapse)
- `resting_potential`: -70 mV
- `threshold_potential`: -40 mV
- `myelin`: Myelination status (random: 70% chance)
- `diameter`: 0.001-0.01 mm (random)
- `length`: 10-1000 units (random)
- `parent_neuron`: Reference to parent neuron

**Key Methods:**
- `action_potential(neuron_id, psp)`: Checks threshold and propagates signal
- `form_synapse(soma, dendrite)`: Creates new synapse connection
- `grow()`: Forms random connection to available neuron

**Action Potential Logic:**
```python
if psp is None or psp >= threshold_potential:
    # Fire to all axon terminals
    for terminal in axon_terminals:
        if terminal.synapse exists:
            terminal.synapse.activate()
```

**Location:** axon.py:9-57

### 4. AxonTerminal (axonterminal.py)

Manages neurotransmitter storage and release at the presynaptic side.

**Attributes:**
- `total_vesicles`: 1000 total vesicles available
- `vesicles_docked`: Currently docked vesicles (ready to release)
- `max_vesicles_docked`: 100 maximum docked at once
- `vesicles_full`: Vesicles filled with neurotransmitters
- `avg_neuro_vesicle`: 1000 neurotransmitters per vesicle
- `neuro_material_available`: Raw material for synthesis (1 billion)
- `synapse`: Reference to the synapse this terminal forms

**Key Methods:**
- `maintain()`: Synthesizes neurotransmitters and docks vesicles
- `synthesize_neurotransmitter()`: Creates neurotransmitters from raw material
- `dock_vesicles()`: Moves filled vesicles to docking zone
- `release_neurotransmitters()`: Releases all docked vesicles into synapse
- `reuptake(material)`: Recycles neurotransmitters back to raw material
- `form_synapse(soma, dendrite)`: Creates synaptic connection

**Vesicle Management Cycle:**
```
Raw Material → Synthesis → Vesicle Filling → Docking → Release → Reuptake
      ↑                                                              ↓
      └─────────────────────────────────────────────────────────────┘
```

**Location:** axonterminal.py:7-63

### 5. Synapse (synapse.py)

Represents the synaptic connection between neurons.

**Attributes:**
- `total_receptors`: 1000 receptors available
- `active_receptors`: Currently bound receptors
- `neurotransmitters_in_cleft`: Neurotransmitters in synaptic cleft
- `presynaptic_axon_terminal`: Presynaptic terminal reference
- `postsynaptic_soma`: Postsynaptic soma reference
- `postsynaptic_dendrite`: Postsynaptic dendrite reference (optional)
- `potential_controller`: Instance of PotentialController

**Key Methods:**
- `activate()`: Main synaptic transmission sequence
- `clear_receptors(count)`: Unbinds receptors after delay
- `remove_from_cleft()`: Removes neurotransmitters from cleft

**Synaptic Transmission Sequence:**
```
1. Action potential arrives
2. Axon terminal releases neurotransmitters (100 vesicles × 1000 = 100,000 molecules)
3. Neurotransmitters bind to receptors (up to 1000 receptors)
4. Ion channels open based on bound receptors
5. Voltage change calculated via Goldman equation
6. Voltage applied to postsynaptic soma
7. Timer set to clear receptors (200 ms)
8. Timer set to remove from cleft (100 ms)
```

**Receptor Binding Math:**
```python
receptors_available = min(total_receptors - active_receptors, neurotransmitters_in_cleft)
active_receptors += receptors_available

if receptors_available > 0:
    na_change = (total_receptors / receptors_available) / 10.0
    potential_change = goldman_equation(na_change)
```

**Location:** synapse.py:8-89

### 6. PotentialController (potentialcontroller.py)

Calculates membrane potentials using the Goldman-Hodgkin-Katz equation.

**Attributes (Ion Concentrations):**

| Ion | Inside (mM) | Outside (mM) | Ratio | Permeability |
|-----|-------------|--------------|-------|--------------|
| K+  | 148         | 5            | 29.6  | 1.0          |
| Na+ | 10          | 142          | 0.07  | 0.05         |
| Cl- | 4           | 103          | 0.04  | 0.45         |
| Ca2+| 0.001       | 5            | 0.0002| (not used)   |

**Key Methods:**
- `goldman_equation(pk, k_i, k_o, pna, na_i, na_o, pcl, cl_i, cl_o)`:
  Returns membrane potential in mV
- `calculate_resting_potential()`: Returns -70 mV
- `postsynaptic_potential(na_change, cl_change)`: Calculates new potential with ion changes
- `change_in_potential(na_change, cl_change)`: Returns change from resting potential

**Goldman Equation:**
```
V = 61.5 × log₁₀[(Pk×K_out + Pna×Na_out + Pcl×Cl_in) / (Pk×K_in + Pna×Na_in + Pcl×Cl_out)]
```

**Why This Matters:**
- More realistic than simple summation
- Accounts for different ion permeabilities
- Produces biologically accurate voltage changes
- Enables proper EPSP/IPSP modeling

**Location:** potentialcontroller.py:4-41

### 7. Receptor (receptor.py)

Models postsynaptic receptors (currently simplified).

**Attributes:**
- `receptor_type`: "ionotropic" or "metabotropic"
- `neurotransmitter_type`: Type of neurotransmitter (ACh, Glutamate, GABA)
- `bound_ligand_type`: Current binding state
- `dendrite`: Dendrite location (optional)
- `soma`: Soma location

**Receptor Types:**
- **Ionotropic**: Fast, direct ion channel opening (implemented)
- **Metabotropic**: Slow, G-protein coupled (planned)

**Note:** In current implementation, receptor behavior is abstracted into the synapse class for efficiency. Individual receptor objects are not instantiated.

**Location:** receptor.py:4-35

### 8. Vesicle (vesicle.py)

Represents synaptic vesicles (currently simplified).

**Attributes:**
- `neurotransmitters`: Array of neurotransmitter objects

**Note:** In current implementation, vesicle management is abstracted into the AxonTerminal class using numerical counts rather than individual vesicle objects for performance.

**Location:** vesicle.py:3-10

### 9. Neurotransmitter (neurotransmitter.py)

Represents neurotransmitter molecules.

**Attributes:**
- `type`: Default is "glutamate" (excitatory)

**Note:** Currently simplified; individual molecules are tracked numerically in the synapse and axon terminal.

**Location:** neurotransmitter.py:1-2

### 10. Dendrite (dendrite.py)

Represents dendritic structures (currently minimal implementation).

**Attributes:**
- `neuron`: Parent neuron reference
- `synapses`: List of synapses on this dendrite

**Note:** In current implementation, synapses connect directly to soma. Dendrite class exists for future spatial modeling.

**Location:** dendrite.py:4-10

### 11. ExtraCellularSpace (extracellularspace.py)

Manages the pool of available neurons for connection.

**Key Methods:**
- `available_neuron()`: Returns a new neuron instance

**Usage:** When an axon grows, it requests an available neuron from the extracellular space to form a connection.

**Location:** extracellularspace.py:3-6

### 12. Brain (brain.py)

Main simulation entry point and network creator.

**Key Functions:**
- `create_network()`: Builds a 3-layer network with specified connectivity

**Default Network Structure:**
```
Layer 1 (Input):    9 neurons
    ├─ neurons 0-3  → Layer 2 neurons 0-1
    └─ neurons 5-8  → Layer 2 neurons 3-4

Layer 2 (Hidden):   5 neurons
    ├─ neurons 0-1  → Layer 3 neuron 0
    └─ neurons 3-4  → Layer 3 neuron 1

Layer 3 (Output):   2 neurons
```

**Main Loop:**
```python
while True:
    input("")  # Wait for user input
    network[0][0].fire()  # Fire specific input neurons
    network[0][1].fire()
    network[0][8].fire()
    network[0][7].fire()
```

**Location:** brain.py:26-70

## Utility Components

### Logger (logger.py)

Simple logging system with enable/disable flag.

**Global Variables:**
- `output_log`: Boolean flag to enable/disable logging

**Functions:**
- `log(message)`: Prints message if output_log is True

**Location:** logger.py:1-6

### TimeUtils (timeutils.py)

Threading utilities for timed callbacks.

**Classes:**
- `ThreadJob`: Runs callback at intervals using threading

**Functions:**
- `set_interval(func, sec)`: Recursively schedules function calls

**Note:** Current implementation uses `threading.Timer` directly in synapse.py and soma.py for better control.

**Location:** timeutils.py:3-29

### NeuronChart (neuron_chart.py)

Network visualization using NetworkX and Matplotlib.

**Purpose:** Creates graph visualizations of neural networks.

**Dependencies:**
- pandas
- numpy
- networkx
- matplotlib

**Note:** Currently contains example code; integration with main network pending.

**Location:** neuron_chart.py:1-18

## Data Flow

### Complete Signal Propagation

```
1. Presynaptic Neuron Fires
   └─> axon.action_potential(neuron_id, None)

2. Axon Checks Threshold (always passes if fired manually)
   └─> Iterates through all axon_terminals

3. Each Axon Terminal Activates Its Synapse
   └─> synapse.activate()

4. Synapse Releases Neurotransmitters
   └─> axon_terminal.release_neurotransmitters()
   └─> neurotransmitters_in_cleft += (100 docked vesicles × 1000) = 100,000

5. Receptors Bind Neurotransmitters
   └─> active_receptors += min(available_receptors, neurotransmitters_in_cleft)
   └─> Calculate na_change based on receptor activation

6. Calculate Voltage Change
   └─> potential_controller.change_in_potential(na_change)
   └─> Uses Goldman equation with modified Na+ permeability

7. Apply to Postsynaptic Soma
   └─> postsynaptic_soma.apply_voltage_change(potential_change)
   └─> soma.voltage_change += potential_change
   └─> soma.dissipate_potential() scheduled

8. Check Postsynaptic Threshold
   └─> parent_neuron.axon.action_potential(id, resting + voltage_change)
   └─> If voltage >= -40 mV, repeat from step 1 for this neuron

9. Cleanup
   └─> Timer(0.2s): Clear receptors
   └─> Timer(0.1s): Remove from cleft and reuptake
```

### Timing Characteristics

- **Receptor activation**: Instantaneous
- **Receptor clearing**: 200 ms
- **Neurotransmitter removal**: 100 ms
- **Voltage dissipation**: (voltage_change / 80) seconds

Example: A 10 mV change dissipates in 0.125 seconds

## Design Decisions

### 1. Numerical Efficiency
Instead of creating 1000 receptor objects and 1000 vesicle objects per synapse, the system uses numerical counts. This provides:
- Faster simulation speed
- Lower memory usage
- Identical functional behavior

### 2. Timer-Based Dynamics
Uses Python's `threading.Timer` for time-dependent processes:
- Receptor unbinding
- Neurotransmitter removal
- Voltage dissipation

This allows asynchronous, event-driven simulation.

### 3. Goldman Equation Accuracy
Rather than arbitrary voltage changes, the system uses the biologically accurate Goldman-Hodgkin-Katz equation, which:
- Models realistic ion flow
- Produces accurate voltage changes
- Enables future expansion to inhibitory synapses (Cl- channels)

### 4. Modular Architecture
Each biological component is a separate class, enabling:
- Easy understanding of biological processes
- Simple modification and extension
- Clear mapping to real neuroscience

## Performance Considerations

### Current Limitations
- Threading overhead with many neurons firing rapidly
- No GPU acceleration
- Python GIL limitations for true parallelism

### Optimization Opportunities
1. Use NumPy arrays for large neuron populations
2. Implement event queue instead of individual timers
3. Batch receptor calculations
4. Use Cython for performance-critical sections

## Future Architecture Extensions

Based on TODO.txt and code comments:

### 1. Synaptic Plasticity
```python
class Synapse:
    def hebbian_strengthening(self):
        if self.active_receptors > threshold and other_synapse.active:
            self.total_receptors += growth_rate
        else:
            self.total_receptors -= decay_rate
```

### 2. State Persistence
```python
class Brain:
    def save_state(self, filename):
        # Save neuron positions, connections, receptor counts
        pass

    def load_state(self, filename):
        # Restore network from file
        pass
```

### 3. Spatial Positioning
```python
class Neuron:
    position = (x, y, z)  # 3D coordinates

    def distance_to(self, other_neuron):
        return euclidean_distance(self.position, other_neuron.position)
```

### 4. Inhibitory Synapses
```python
class Synapse:
    synapse_type = 'excitatory'  # or 'inhibitory'

    def activate(self):
        if self.synapse_type == 'inhibitory':
            cl_change = calculate_cl_change()
            potential_change = controller.change_in_potential(0, cl_change)
            # Results in negative (hyperpolarizing) change
```

## Conclusion

Cerebro's architecture balances biological accuracy with computational efficiency. The modular design makes it easy to understand, modify, and extend while maintaining realistic neuronal behavior based on established neuroscience principles.
