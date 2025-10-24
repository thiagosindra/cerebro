# Cerebro Usage Examples

Practical examples demonstrating how to use the Cerebro neuron simulator for various scenarios.

## Table of Contents

1. [Basic Neuron Creation](#basic-neuron-creation)
2. [Simple Two-Neuron Connection](#simple-two-neuron-connection)
3. [Testing Spatial Summation](#testing-spatial-summation)
4. [Testing Temporal Summation](#testing-temporal-summation)
5. [Building Multi-Layer Networks](#building-multi-layer-networks)
6. [Understanding Action Potentials](#understanding-action-potentials)
7. [Monitoring Synaptic Activity](#monitoring-synaptic-activity)
8. [Custom Network Architectures](#custom-network-architectures)
9. [Exploring Goldman Equation](#exploring-goldman-equation)

---

## Basic Neuron Creation

Create a single neuron and examine its properties.

```python
import neuron
import logger

# Enable logging to see what happens
logger.output_log = True

# Create a neuron
my_neuron = neuron.Neuron(layer=1)

print(f"Neuron ID: {my_neuron.id}")
print(f"Neuron Layer: {my_neuron.layer}")
print(f"Neuron Type: {my_neuron.type}")
print(f"Axon myelinated: {my_neuron.axon.myelin}")
print(f"Axon diameter: {my_neuron.axon.diameter} mm")
print(f"Axon length: {my_neuron.axon.length} units")
print(f"Resting potential: {my_neuron.axon.resting_potential} mV")
print(f"Threshold: {my_neuron.axon.threshold_potential} mV")
```

**Output:**
```
creating neuron 42567 on layer 1
Neuron ID: 42567
Neuron Layer: 1
Neuron Type: pyramidal
Axon myelinated: True
Axon diameter: 0.0053 mm
Axon length: 421 units
Resting potential: -70 mV
Threshold: -40 mV
```

---

## Simple Two-Neuron Connection

Create two neurons and form a synapse between them.

```python
import neuron
import logger
import time

logger.output_log = True

# Create presynaptic and postsynaptic neurons
presynaptic = neuron.Neuron(layer=1)
postsynaptic = neuron.Neuron(layer=2)

# Form synaptic connection
presynaptic.axon.form_synapse(postsynaptic.soma, None)

# Fire the presynaptic neuron
print("\n=== Firing presynaptic neuron ===")
presynaptic.fire()

# Wait to see dissipation
time.sleep(1)
print("\n=== Checking postsynaptic voltage ===")
print(f"Postsynaptic voltage change: {postsynaptic.soma.voltage_change} mV")
```

**Output:**
```
creating neuron 85321 on layer 1
creating neuron 12487 on layer 2
creating synapse between 85321 and 12487

=== Firing presynaptic neuron ===
Trying to trigger AP on 85321 with psp None

ACTION POTENTIAL TRIGGERED by neuron 85321 from layer 1

receptors active: 1000 and available: 1000
clearing: 1000
dissipated 1.0 after 0.01 seconds

=== Checking postsynaptic voltage ===
Postsynaptic voltage change: 0 mV
```

---

## Testing Spatial Summation

Multiple presynaptic neurons firing simultaneously to one postsynaptic neuron.

```python
import neuron
import logger

logger.output_log = True

# Create one postsynaptic neuron
postsynaptic = neuron.Neuron(layer=2)

# Create multiple presynaptic neurons
presynaptic_neurons = []
for i in range(5):
    pre = neuron.Neuron(layer=1)
    pre.axon.form_synapse(postsynaptic.soma, None)
    presynaptic_neurons.append(pre)

# Fire all presynaptic neurons simultaneously
print("\n=== Firing 5 neurons simultaneously (spatial summation) ===")
for pre in presynaptic_neurons:
    pre.fire()

# Check if postsynaptic neuron fires
print(f"\nPostsynaptic voltage: {postsynaptic.soma.voltage_change} mV")
```

**Expected Behavior:**
- Each synapse contributes a voltage change
- Multiple EPSPs summate spatially
- If total voltage exceeds threshold (-40 mV), postsynaptic neuron fires

---

## Testing Temporal Summation

Single presynaptic neuron firing multiple times in quick succession.

```python
import neuron
import logger
import time

logger.output_log = True

# Create connection
presynaptic = neuron.Neuron(layer=1)
postsynaptic = neuron.Neuron(layer=2)
presynaptic.axon.form_synapse(postsynaptic.soma, None)

# Fire multiple times with short intervals
print("\n=== Temporal summation test ===")
for i in range(10):
    print(f"\nFiring #{i+1}")
    presynaptic.fire()
    print(f"Postsynaptic voltage: {postsynaptic.soma.voltage_change} mV")
    time.sleep(0.05)  # 50 ms between spikes

print(f"\nFinal postsynaptic voltage: {postsynaptic.soma.voltage_change} mV")
```

**Expected Behavior:**
- Voltage accumulates faster than it dissipates
- Eventually may reach threshold and trigger action potential
- Demonstrates temporal integration in the soma

---

## Building Multi-Layer Networks

Create a feedforward network with multiple layers.

```python
import neuron
import logger

logger.output_log = False  # Disable for clarity

def create_layered_network(layer_sizes, connectivity='full'):
    """
    Creates a multi-layer network.

    Args:
        layer_sizes: List of integers [layer1_size, layer2_size, ...]
        connectivity: 'full' for all-to-all, 'sparse' for random subset

    Returns:
        List of layers, each containing neuron instances
    """
    network = []

    # Create layers
    for layer_idx, size in enumerate(layer_sizes):
        layer = []
        for _ in range(size):
            n = neuron.Neuron(layer=layer_idx + 1)
            layer.append(n)
        network.append(layer)

    # Connect layers
    for layer_idx in range(len(network) - 1):
        current_layer = network[layer_idx]
        next_layer = network[layer_idx + 1]

        if connectivity == 'full':
            # All-to-all connections
            for pre_neuron in current_layer:
                for post_neuron in next_layer:
                    pre_neuron.axon.form_synapse(post_neuron.soma, None)

        elif connectivity == 'sparse':
            # Each neuron connects to 2 random neurons in next layer
            import random
            for pre_neuron in current_layer:
                targets = random.sample(next_layer, min(2, len(next_layer)))
                for post_neuron in targets:
                    pre_neuron.axon.form_synapse(post_neuron.soma, None)

    return network

# Create 4-layer network: 10 -> 6 -> 4 -> 2
network = create_layered_network([10, 6, 4, 2], connectivity='full')

print(f"Created network with {len(network)} layers:")
for i, layer in enumerate(network):
    print(f"  Layer {i+1}: {len(layer)} neurons")
    if i < len(network) - 1:
        synapses = sum(len(n.axon.axon_terminals) for n in layer)
        print(f"    -> {synapses} synapses to next layer")

# Fire input layer
print("\n=== Firing layer 1 ===")
logger.output_log = True
for n in network[0][:3]:  # Fire first 3 neurons
    n.fire()
```

---

## Understanding Action Potentials

Explore the threshold mechanism.

```python
import neuron
import logger
from potentialcontroller import PotentialController

logger.output_log = True

# Create neuron
test_neuron = neuron.Neuron(layer=1)

# Test different PSP values
print("=== Testing Action Potential Threshold ===\n")

test_voltages = [-50, -45, -40, -35, -30]

for voltage in test_voltages:
    print(f"\nTesting PSP = {voltage} mV")
    test_neuron.axon.action_potential(test_neuron.id, voltage)

print("\nThreshold is at -40 mV")
print("Voltages >= -40 mV trigger action potential")
print("Voltages < -40 mV do not trigger")
```

**Output:**
```
=== Testing Action Potential Threshold ===

Testing PSP = -50 mV
Trying to trigger AP on 12345 with psp -50
(No action potential)

Testing PSP = -45 mV
Trying to trigger AP on 12345 with psp -45
(No action potential)

Testing PSP = -40 mV
Trying to trigger AP on 12345 with psp -40

ACTION POTENTIAL TRIGGERED by neuron 12345 from layer 1

Testing PSP = -35 mV
Trying to trigger AP on 12345 with psp -35

ACTION POTENTIAL TRIGGERED by neuron 12345 from layer 1
```

---

## Monitoring Synaptic Activity

Track receptor binding and neurotransmitter dynamics.

```python
import neuron
import logger

logger.output_log = False

# Create connection
pre = neuron.Neuron(layer=1)
post = neuron.Neuron(layer=2)
pre.axon.form_synapse(post.soma, None)

# Get synapse reference
synapse = pre.axon.axon_terminals[0].synapse

print("=== Initial State ===")
print(f"Total receptors: {synapse.total_receptors}")
print(f"Active receptors: {synapse.active_receptors}")
print(f"Neurotransmitters in cleft: {synapse.neurotransmitters_in_cleft}")

# Get axon terminal reference
terminal = pre.axon.axon_terminals[0]

print("\n=== Axon Terminal State ===")
print(f"Total vesicles: {terminal.total_vesicles}")
print(f"Docked vesicles: {terminal.vesicles_docked}")
print(f"Full vesicles: {terminal.vesicles_full}")
print(f"Neurotransmitter material: {terminal.neuro_material_available}")

# Fire and check state
print("\n=== Firing Presynaptic Neuron ===")
pre.fire()

import time
time.sleep(0.05)  # Let release happen

print("\n=== State After Firing ===")
print(f"Neurotransmitters in cleft: {synapse.neurotransmitters_in_cleft}")
print(f"Active receptors: {synapse.active_receptors}")
print(f"Docked vesicles remaining: {terminal.vesicles_docked}")

# Wait for cleanup
time.sleep(0.3)

print("\n=== State After Cleanup ===")
print(f"Neurotransmitters in cleft: {synapse.neurotransmitters_in_cleft}")
print(f"Active receptors: {synapse.active_receptors}")
print(f"Docked vesicles (refilled): {terminal.vesicles_docked}")
```

---

## Custom Network Architectures

Build specific network patterns.

### Convergent Network
Multiple inputs → single output

```python
import neuron
import logger

logger.output_log = False

# Create convergent network
input_neurons = [neuron.Neuron(layer=1) for _ in range(10)]
output_neuron = neuron.Neuron(layer=2)

# All inputs converge to one output
for inp in input_neurons:
    inp.axon.form_synapse(output_neuron.soma, None)

print(f"Created convergent network:")
print(f"  {len(input_neurons)} input neurons")
print(f"  1 output neuron")
print(f"  {len(output_neuron.soma.parent_neuron.axon.axon_terminals)} incoming synapses")
```

### Divergent Network
Single input → multiple outputs

```python
import neuron
import logger

logger.output_log = False

# Create divergent network
input_neuron = neuron.Neuron(layer=1)
output_neurons = [neuron.Neuron(layer=2) for _ in range(10)]

# One input diverges to many outputs
for out in output_neurons:
    input_neuron.axon.form_synapse(out.soma, None)

print(f"Created divergent network:")
print(f"  1 input neuron")
print(f"  {len(output_neurons)} output neurons")
print(f"  {len(input_neuron.axon.axon_terminals)} outgoing synapses")
```

### Recurrent Network
Neurons connect back to previous layers

```python
import neuron
import logger

logger.output_log = False

# Create layers
layer1 = [neuron.Neuron(layer=1) for _ in range(3)]
layer2 = [neuron.Neuron(layer=2) for _ in range(3)]

# Forward connections
for n1 in layer1:
    for n2 in layer2:
        n1.axon.form_synapse(n2.soma, None)

# Recurrent connections (layer 2 back to layer 1)
for n2 in layer2:
    for n1 in layer1:
        n2.axon.form_synapse(n1.soma, None)

print(f"Created recurrent network:")
print(f"  Layer 1: {len(layer1)} neurons")
print(f"  Layer 2: {len(layer2)} neurons")
print(f"  Forward synapses: {sum(len(n.axon.axon_terminals) for n in layer1)}")
print(f"  Recurrent synapses: {sum(len(n.axon.axon_terminals) for n in layer2)}")
```

---

## Exploring Goldman Equation

Understand how ion permeability affects membrane potential.

```python
from potentialcontroller import PotentialController

controller = PotentialController()

print("=== Goldman Equation Exploration ===\n")

# Resting potential
resting = controller.calculate_resting_potential()
print(f"Resting potential: {resting:.2f} mV")

# Effect of Na+ permeability changes
print("\n=== Effect of Na+ Permeability Changes ===")
na_changes = [0, 0.1, 0.5, 1.0, 2.0, 5.0]

for na_change in na_changes:
    new_potential = controller.postsynaptic_potential(na_change=na_change)
    change = controller.change_in_potential(na_change=na_change)
    print(f"Na+ change: {na_change:4.1f} → Potential: {new_potential:6.2f} mV → Change: {change:+6.2f} mV")

# Effect of Cl- permeability changes
print("\n=== Effect of Cl- Permeability Changes ===")
cl_changes = [0, 0.1, 0.5, 1.0, 2.0, 5.0]

for cl_change in cl_changes:
    new_potential = controller.postsynaptic_potential(cl_change=cl_change)
    change = controller.change_in_potential(cl_change=cl_change)
    print(f"Cl- change: {cl_change:4.1f} → Potential: {new_potential:6.2f} mV → Change: {change:+6.2f} mV")

print("\n=== Interpretation ===")
print("Increasing Na+ permeability → Depolarization (more positive)")
print("Increasing Cl- permeability → Hyperpolarization (more negative)")
```

**Sample Output:**
```
=== Goldman Equation Exploration ===

Resting potential: -70.00 mV

=== Effect of Na+ Permeability Changes ===
Na+ change:  0.0 → Potential: -70.00 mV → Change:  +0.00 mV
Na+ change:  0.1 → Potential: -68.45 mV → Change:  +1.55 mV
Na+ change:  0.5 → Potential: -63.21 mV → Change:  +6.79 mV
Na+ change:  1.0 → Potential: -56.84 mV → Change: +13.16 mV
Na+ change:  2.0 → Potential: -45.32 mV → Change: +24.68 mV
Na+ change:  5.0 → Potential: -25.71 mV → Change: +44.29 mV

=== Effect of Cl- Permeability Changes ===
Cl- change:  0.0 → Potential: -70.00 mV → Change:  +0.00 mV
Cl- change:  0.1 → Potential: -70.87 mV → Change:  -0.87 mV
Cl- change:  0.5 → Potential: -73.42 mV → Change:  -3.42 mV
Cl- change:  1.0 → Potential: -76.12 mV → Change:  -6.12 mV
Cl- change:  2.0 → Potential: -80.34 mV → Change: -10.34 mV
Cl- change:  5.0 → Potential: -87.56 mV → Change: -17.56 mV
```

---

## Running the Default Network

The `brain.py` file contains a pre-configured network simulation.

```bash
python brain.py
```

**Interactive Usage:**
1. Press Enter to fire specific input neurons
2. Watch signal propagation through the network
3. Observe which neurons reach threshold and fire
4. Use Ctrl+C to exit

**Network Structure:**
```
Layer 1: 9 neurons (indices 0-8)
  ├─ neurons[0-3] → Layer 2 neurons[0-1]
  └─ neurons[5-8] → Layer 2 neurons[3-4]

Layer 2: 5 neurons (indices 0-4)
  ├─ neurons[0-1] → Layer 3 neuron[0]
  └─ neurons[3-4] → Layer 3 neuron[1]

Layer 3: 2 neurons (indices 0-1)
```

**Default Firing Pattern:**
Each Enter press fires: neurons[0][0], neurons[0][1], neurons[0][8], neurons[0][7]

---

## Best Practices

### 1. Always Enable Logging for Debugging
```python
import logger
logger.output_log = True
```

### 2. Allow Time for Timers to Complete
```python
import time
neuron.fire()
time.sleep(0.3)  # Wait for receptor clearing and reuptake
```

### 3. Check Neuron State Before Drawing Conclusions
```python
print(f"Soma voltage: {neuron.soma.voltage_change} mV")
print(f"Axon terminals: {len(neuron.axon.axon_terminals)}")
```

### 4. Use Layers for Organization
```python
# Group neurons by function
sensory_layer = [neuron.Neuron(layer=1) for _ in range(10)]
motor_layer = [neuron.Neuron(layer=2) for _ in range(5)]
```

### 5. Build Networks Incrementally
```python
# Create neurons first
neurons = [neuron.Neuron(layer=i) for i in range(10)]

# Then form connections
for i in range(9):
    neurons[i].axon.form_synapse(neurons[i+1].soma, None)
```

---

## Advanced Topics

### Simulating Learning (Future Enhancement)

Based on TODO.txt, synaptic plasticity could be implemented:

```python
# Pseudocode for Hebbian learning
class Synapse:
    def hebbian_update(self, other_synapse):
        if self.active_receptors > threshold:
            if other_synapse.active_receptors > threshold:
                # Both active - strengthen
                self.total_receptors += growth_rate
            else:
                # Only this active - weaken
                self.total_receptors -= decay_rate
```

### Saving Network State (Future Enhancement)

```python
# Pseudocode for state persistence
import json

def save_network(network, filename):
    state = {
        'neurons': [
            {
                'id': n.id,
                'layer': n.layer,
                'connections': [terminal.synapse.postsynaptic_soma.parent_neuron.id
                                for terminal in n.axon.axon_terminals]
            }
            for layer in network for n in layer
        ]
    }
    with open(filename, 'w') as f:
        json.dump(state, f)
```

---

## Troubleshooting

### Neuron Not Firing
**Problem:** Postsynaptic neuron doesn't fire despite receiving input.

**Solution:**
- Check if voltage reaches threshold: `print(neuron.soma.voltage_change)`
- Ensure enough presynaptic neurons fire simultaneously
- Verify synaptic connections exist

### No Logging Output
**Problem:** No debug messages appear.

**Solution:**
```python
import logger
logger.output_log = True
```

### Unexpected Behavior
**Problem:** Network behaves strangely.

**Solution:**
- Add delays between operations: `time.sleep(0.3)`
- Check axon terminal vesicle counts
- Verify synapses formed correctly

---

## Next Steps

1. Experiment with different network architectures
2. Try varying the number of neurons per layer
3. Adjust connectivity patterns (full vs sparse)
4. Explore threshold effects by modifying `Axon.threshold_potential`
5. Implement visualization using `neuron_chart.py`

Happy simulating!
