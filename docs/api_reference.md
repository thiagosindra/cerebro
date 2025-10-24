# Cerebro API Reference

Complete API documentation for all classes and methods in the Cerebro neuron simulator.

## Table of Contents

1. [Neuron](#neuron)
2. [Soma](#soma)
3. [Axon](#axon)
4. [AxonTerminal](#axonterminal)
5. [Synapse](#synapse)
6. [Receptor](#receptor)
7. [Dendrite](#dendrite)
8. [Vesicle](#vesicle)
9. [Neurotransmitter](#neurotransmitter)
10. [PotentialController](#potentialcontroller)
11. [ExtraCellularSpace](#extracellularspace)
12. [Logger](#logger)
13. [TimeUtils](#timeutils)

---

## Neuron

**File:** `neuron.py`

Main class representing a complete biological neuron.

### Class: `Neuron`

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `id` | int | Unique random identifier (1-100000) |
| `type` | str | Neuron type (default: "pyramidal") |
| `soma` | Soma | Cell body instance |
| `axon` | Axon | Axon instance |
| `layer` | int | Network layer assignment |

#### Methods

##### `__init__(layer)`

Creates a new neuron instance.

**Parameters:**
- `layer` (int): The network layer this neuron belongs to

**Behavior:**
- Generates random unique ID
- Creates soma instance
- Creates axon instance
- Logs neuron creation

**Example:**
```python
neuron1 = neuron.Neuron(layer=1)
# Creates neuron in layer 1 with random ID
```

**Location:** neuron.py:15-20

---

##### `develop_connection()`

Initiates axon growth to form new synaptic connections.

**Parameters:** None

**Returns:** None

**Behavior:**
- Calls `axon.grow()` to find and connect to available neuron

**Example:**
```python
neuron1.develop_connection()
# Neuron grows axon and forms random synapse
```

**Location:** neuron.py:22-23

---

##### `fire()`

Triggers an action potential in this neuron.

**Parameters:** None

**Returns:** None

**Behavior:**
- Calls `axon.action_potential()` with neuron ID
- Propagates signal to all connected synapses

**Example:**
```python
neuron1.fire()
# Triggers action potential
```

**Location:** neuron.py:25-26

---

## Soma

**File:** `soma.py`

Represents the cell body that integrates incoming postsynaptic potentials.

### Class: `Soma`

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `voltage_change` | float | Accumulated voltage from PSPs (default: 0) |
| `parent_neuron` | Neuron | Reference to parent neuron |

#### Methods

##### `__init__(parent_neuron)`

Creates a soma instance.

**Parameters:**
- `parent_neuron` (Neuron): The neuron this soma belongs to

**Location:** soma.py:15-16

---

##### `apply_voltage_change(voltage_change)`

Applies incoming voltage change and checks for action potential threshold.

**Parameters:**
- `voltage_change` (float): Voltage change in mV (can be positive or negative)

**Returns:** None

**Behavior:**
1. Adds voltage_change to accumulated voltage
2. Passes total voltage to axon for threshold check
3. Schedules voltage dissipation

**Example:**
```python
soma.apply_voltage_change(5.2)  # Add 5.2 mV
# Total voltage now checked against threshold
```

**Location:** soma.py:18-21

---

##### `dissipate_potential(voltage_to_dissipate)`

Schedules voltage dissipation over time.

**Parameters:**
- `voltage_to_dissipate` (float): Amount of voltage to dissipate in mV

**Returns:** None

**Behavior:**
- Creates timer to call `reduce_voltage_change()` after delay
- Delay calculated as: `voltage_to_dissipate / 80` seconds
- Interval calculated as: `voltage_to_dissipate / 100`

**Location:** soma.py:23-25

---

##### `reduce_voltage_change(voltage_to_dissipate, interval)`

Reduces accumulated voltage after timer expires.

**Parameters:**
- `voltage_to_dissipate` (float): Amount to reduce in mV
- `interval` (float): Time interval that passed

**Returns:** None

**Behavior:**
- Subtracts voltage from voltage_change
- Ensures voltage_change doesn't go below 0
- Logs dissipation event

**Location:** soma.py:27-31

---

## Axon

**File:** `axon.py`

Represents the axon that generates and propagates action potentials.

### Class: `Axon`

#### Attributes

| Attribute | Type | Default | Description |
|-----------|------|---------|-------------|
| `axon_terminals` | list | [] | List of AxonTerminal instances |
| `resting_potential` | float | -70 | Resting membrane potential in mV |
| `threshold_potential` | float | -40 | Action potential threshold in mV |
| `parent_neuron` | Neuron | - | Parent neuron reference |
| `myelin` | bool | Random (70%) | Myelination status |
| `diameter` | float | Random (0.001-0.01) | Diameter in mm |
| `length` | int | Random (10-1000) | Length in arbitrary units |

#### Methods

##### `__init__(parent_neuron, myelin=None, diameter=None, length=None)`

Creates an axon instance.

**Parameters:**
- `parent_neuron` (Neuron): Parent neuron reference
- `myelin` (bool, optional): Myelination status (random if None)
- `diameter` (float, optional): Diameter in mm (random if None)
- `length` (int, optional): Length (random if None)

**Behavior:**
- Initializes empty axon_terminals list
- Sets myelin (70% chance if random)
- Sets diameter (0.001-0.01 mm if random)
- Sets length (10-1000 units if random)

**Location:** axon.py:20-37

---

##### `action_potential(neuron_id, psp=None)`

Checks threshold and propagates action potential.

**Parameters:**
- `neuron_id` (int): ID of neuron (for logging)
- `psp` (float, optional): Postsynaptic potential in mV

**Returns:** None

**Behavior:**
1. If `psp` is None OR `psp >= threshold_potential`:
   - Logs action potential trigger
   - Activates all synapses in all axon terminals
2. Otherwise: Does nothing (subthreshold)

**Example:**
```python
axon.action_potential(12345, -35)  # Fires (above -40 threshold)
axon.action_potential(12345, -50)  # Does not fire (below threshold)
axon.action_potential(12345, None)  # Fires (manual trigger)
```

**Location:** axon.py:39-47

---

##### `form_synapse(soma, dendrite)`

Creates a new axon terminal and forms synaptic connection.

**Parameters:**
- `soma` (Soma): Postsynaptic soma to connect to
- `dendrite` (Dendrite or None): Postsynaptic dendrite (can be None)

**Returns:** None

**Behavior:**
1. Creates new AxonTerminal instance
2. Adds terminal to axon_terminals list
3. Calls terminal's form_synapse method

**Example:**
```python
presynaptic_neuron.axon.form_synapse(postsynaptic_neuron.soma, None)
```

**Location:** axon.py:49-52

---

##### `grow()`

Forms synapse with a random available neuron.

**Parameters:** None

**Returns:** None

**Behavior:**
1. Requests neuron from ExtraCellularSpace
2. Forms synapse with that neuron's soma

**Location:** axon.py:54-56

---

## AxonTerminal

**File:** `axonterminal.py`

Manages neurotransmitter synthesis, storage, and release.

### Class: `AxonTerminal`

#### Attributes

| Attribute | Type | Default | Description |
|-----------|------|---------|-------------|
| `total_vesicles` | int | 1000 | Total vesicles available |
| `vesicles_docked` | int | 0 | Vesicles ready to release |
| `max_vesicles_docked` | int | 100 | Maximum docked vesicles |
| `vesicles_full` | int | 0 | Filled vesicles not yet docked |
| `neuro_in_vesicle` | int | 0 | Current neurotransmitters in vesicle being filled |
| `avg_neuro_vesicle` | int | 1000 | Average neurotransmitters per vesicle |
| `neuro_material_available` | int | 1000000000 | Raw material for synthesis |
| `synapse` | Synapse | None | Synapse this terminal forms |
| `axon` | Axon | - | Parent axon reference |

#### Methods

##### `__init__(axon)`

Creates axon terminal instance.

**Parameters:**
- `axon` (Axon): Parent axon reference

**Behavior:**
- Calls `maintain()` to synthesize and dock vesicles
- Stores axon reference

**Location:** axonterminal.py:20-23

---

##### `maintain()`

Performs maintenance: synthesis and docking.

**Parameters:** None

**Returns:** None

**Behavior:**
1. Calls `synthesize_neurotransmitter()`
2. Calls `dock_vesicles()`

**Location:** axonterminal.py:25-28

---

##### `synthesize_neurotransmitter()`

Synthesizes neurotransmitters and fills vesicles.

**Parameters:** None

**Returns:** None

**Behavior:**
- Loops while: vesicles_full < (total_vesicles - vesicles_docked) AND material available
- Fills vesicles with avg_neuro_vesicle neurotransmitters
- Decrements neuro_material_available

**Location:** axonterminal.py:43-51

---

##### `dock_vesicles()`

Docks filled vesicles to release sites.

**Parameters:** None

**Returns:** None

**Behavior:**
- Calculates how many vesicles can be docked (max 100)
- Moves vesicles from vesicles_full to vesicles_docked

**Location:** axonterminal.py:33-41

---

##### `release_neurotransmitters()`

Releases all docked vesicles into synaptic cleft.

**Parameters:** None

**Returns:** None

**Behavior:**
- Adds (vesicles_docked × avg_neuro_vesicle) to synapse cleft
- Resets vesicles_docked to 0

**Example:**
```python
# If 100 vesicles docked, releases 100,000 neurotransmitters
terminal.release_neurotransmitters()
```

**Location:** axonterminal.py:53-58

---

##### `reuptake(neuro_material_available)`

Reuptakes neurotransmitters from synaptic cleft.

**Parameters:**
- `neuro_material_available` (int): Amount of material to reuptake

**Returns:** None

**Behavior:**
1. Adds material to neuro_material_available
2. Calls maintain() to synthesize and dock new vesicles

**Location:** axonterminal.py:60-62

---

##### `form_synapse(soma, dendrite)`

Creates synaptic connection.

**Parameters:**
- `soma` (Soma): Postsynaptic soma
- `dendrite` (Dendrite or None): Postsynaptic dendrite

**Returns:** None

**Behavior:**
- Creates new Synapse instance
- Stores reference in self.synapse

**Location:** axonterminal.py:30-31

---

## Synapse

**File:** `synapse.py`

Represents the synaptic connection and transmission mechanism.

### Class: `Synapse`

#### Attributes

| Attribute | Type | Default | Description |
|-----------|------|---------|-------------|
| `total_receptors` | int | 1000 | Total receptors available |
| `active_receptors` | int | 0 | Currently bound receptors |
| `neurotransmitters_in_cleft` | int | 0 | Neurotransmitters in synaptic cleft |
| `presynaptic_axon_terminal` | AxonTerminal | - | Presynaptic terminal |
| `postsynaptic_soma` | Soma | - | Postsynaptic soma |
| `postsynaptic_dendrite` | Dendrite | None | Postsynaptic dendrite (optional) |
| `potential_controller` | PotentialController | - | Voltage calculation instance |

#### Methods

##### `__init__(presynaptic_axon_terminal, postsynaptic_soma, postsynaptic_dendrite)`

Creates synaptic connection.

**Parameters:**
- `presynaptic_axon_terminal` (AxonTerminal): Presynaptic terminal
- `postsynaptic_soma` (Soma): Postsynaptic soma
- `postsynaptic_dendrite` (Dendrite or None): Postsynaptic dendrite

**Behavior:**
- Stores all references
- Creates PotentialController instance
- Logs synapse creation

**Location:** synapse.py:18-23

---

##### `activate()`

Performs synaptic transmission sequence.

**Parameters:** None

**Returns:** None

**Behavior:**
1. Calls presynaptic_axon_terminal.release_neurotransmitters()
2. Calculates available receptors
3. Binds receptors to neurotransmitters
4. Calculates Na+ permeability change
5. Calculates voltage change via Goldman equation
6. Applies voltage to postsynaptic soma
7. Schedules receptor clearing (200 ms)
8. Schedules neurotransmitter removal (100 ms)

**Algorithm:**
```python
receptors_available = min(
    total_receptors - active_receptors,
    neurotransmitters_in_cleft
)
active_receptors += receptors_available

if receptors_available > 0:
    na_change = (total_receptors / receptors_available) / 10.0

potential_change = potential_controller.change_in_potential(na_change)
postsynaptic_soma.apply_voltage_change(potential_change)

Timer(0.2, clear_receptors, [receptors_available])
Timer(0.1, remove_from_cleft)
```

**Location:** synapse.py:27-74

---

##### `remove_from_cleft()`

Removes neurotransmitters from synaptic cleft via reuptake.

**Parameters:** None

**Returns:** None

**Behavior:**
1. Calls presynaptic_axon_terminal.reuptake() with count
2. Resets neurotransmitters_in_cleft to 0

**Location:** synapse.py:76-82

---

##### `clear_receptors(receptors_to_enable)`

Unbinds receptors after delay.

**Parameters:**
- `receptors_to_enable` (int): Number of receptors to unbind

**Returns:** None

**Behavior:**
- Subtracts from active_receptors
- Ensures active_receptors doesn't go below 0
- Logs clearing event

**Location:** synapse.py:84-88

---

## PotentialController

**File:** `potentialcontroller.py`

Calculates membrane potentials using the Goldman-Hodgkin-Katz equation.

### Class: `PotentialController`

#### Attributes

| Attribute | Type | Value | Description |
|-----------|------|-------|-------------|
| `k_i` | float | 148 | K+ concentration inside (mM) |
| `k_o` | float | 5 | K+ concentration outside (mM) |
| `k_ratio` | float | 29.6 | K+ concentration ratio |
| `pk` | float | 1.0 | K+ permeability at rest |
| `na_i` | float | 10 | Na+ concentration inside (mM) |
| `na_o` | float | 142 | Na+ concentration outside (mM) |
| `na_ratio` | float | 0.07042 | Na+ concentration ratio |
| `pna` | float | 0.05 | Na+ permeability at rest |
| `cl_i` | float | 4 | Cl- concentration inside (mM) |
| `cl_o` | float | 103 | Cl- concentration outside (mM) |
| `cl_ratio` | float | 0.03883 | Cl- concentration ratio |
| `pcl` | float | 0.45 | Cl- permeability at rest |
| `ca_i` | float | 0.001 | Ca2+ concentration inside (mM) |
| `ca_o` | float | 5 | Ca2+ concentration outside (mM) |
| `ca_ratio` | float | 0.0002 | Ca2+ concentration ratio |
| `resting_potential` | float | -70 | Resting potential (mV) |

#### Methods

##### `__init__()`

Creates PotentialController instance.

**Parameters:** None

**Location:** potentialcontroller.py:22-27

---

##### `goldman_equation(pk, k_i, k_o, pna, na_i, na_o, pcl, cl_i, cl_o)`

Calculates membrane potential using Goldman-Hodgkin-Katz equation.

**Parameters:**
- `pk` (float): Potassium permeability
- `k_i` (float): K+ concentration inside (mM)
- `k_o` (float): K+ concentration outside (mM)
- `pna` (float): Sodium permeability
- `na_i` (float): Na+ concentration inside (mM)
- `na_o` (float): Na+ concentration outside (mM)
- `pcl` (float): Chloride permeability
- `cl_i` (float): Cl- concentration inside (mM)
- `cl_o` (float): Cl- concentration outside (mM)

**Returns:** float - Membrane potential in mV

**Formula:**
```
V = 61.5 × log₁₀[(Pk×K_out + Pna×Na_out + Pcl×Cl_in) / (Pk×K_in + Pna×Na_in + Pcl×Cl_out)]
```

**Location:** potentialcontroller.py:29-30

---

##### `calculate_resting_potential()`

Calculates resting membrane potential.

**Parameters:** None

**Returns:** float - Resting potential in mV (approximately -70)

**Behavior:**
- Calls goldman_equation() with resting ion concentrations and permeabilities

**Location:** potentialcontroller.py:32-33

---

##### `postsynaptic_potential(na_change=0, cl_change=0)`

Calculates membrane potential with changed ion permeabilities.

**Parameters:**
- `na_change` (float, default=0): Change in Na+ permeability
- `cl_change` (float, default=0): Change in Cl- permeability

**Returns:** float - New membrane potential in mV

**Behavior:**
- Calls goldman_equation() with modified permeabilities

**Location:** potentialcontroller.py:35-36

---

##### `change_in_potential(na_change=0, cl_change=0)`

Calculates change in membrane potential from resting.

**Parameters:**
- `na_change` (float, default=0): Change in Na+ permeability
- `cl_change` (float, default=0): Change in Cl- permeability

**Returns:** float - Change in potential (mV)

**Behavior:**
```python
change = postsynaptic_potential(na_change, cl_change) - resting_potential
```

**Example:**
```python
controller = PotentialController()
change = controller.change_in_potential(na_change=0.5)
# Returns positive value (depolarization)
```

**Location:** potentialcontroller.py:38-40

---

## Receptor

**File:** `receptor.py`

Represents postsynaptic receptors (simplified in current implementation).

### Class: `Receptor`

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `dendrite` | Dendrite or None | Dendrite location |
| `soma` | Soma | Soma location |
| `receptor_type` | str | "ionotropic" or "metabotropic" |
| `neurotransmitter_type` | str or None | ACh, Glutamate, GABA, etc. |
| `bound_ligand_type` | str or None | "neurotransmitter", "agonist", "antagonist" |

#### Methods

##### `__init__(dendrite, soma, receptor_type)`

Creates receptor instance.

**Parameters:**
- `dendrite` (Dendrite): Dendrite location
- `soma` (Soma): Soma location
- `receptor_type` (str): "ionotropic" or "metabotropic"

**Location:** receptor.py:11-14

---

##### `is_receptor_available()`

Checks if receptor is unbound.

**Parameters:** None

**Returns:** bool - True if bound_ligand_type is None

**Location:** receptor.py:16-17

---

##### `activate_receptor()`

Activates receptor based on type.

**Parameters:** None

**Returns:** Depends on receptor type

**Behavior:**
- If ionotropic: calls activate_ionotropic_receptor()
- If metabotropic: calls activate_metabotropic_receptor()

**Location:** receptor.py:19-27

---

## Dendrite

**File:** `dendrite.py`

Represents dendritic structures (minimal implementation).

### Class: `Dendrite`

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `neuron` | Neuron or None | Parent neuron |
| `synapses` | list | Synapses on this dendrite |

#### Methods

##### `__init__(neuron)`

Creates dendrite instance.

**Parameters:**
- `neuron` (Neuron): Parent neuron

**Location:** dendrite.py:8-9

---

## Vesicle

**File:** `vesicle.py`

Represents synaptic vesicles (simplified).

### Class: `Vesicle`

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `neurotransmitters` | list | Array of Neurotransmitter instances |

#### Methods

##### `__init__()`

Creates vesicle instance (does nothing in current implementation).

**Location:** vesicle.py:6-9

---

## Neurotransmitter

**File:** `neurotransmitter.py`

Represents neurotransmitter molecules.

### Class: `Neurotransmitter`

#### Attributes

| Attribute | Type | Default | Description |
|-----------|------|---------|-------------|
| `type` | str | 'glutamate' | Neurotransmitter type |

**Location:** neurotransmitter.py:1-2

---

## ExtraCellularSpace

**File:** `extracellularspace.py`

Manages pool of available neurons.

### Class: `ExtraCellularSpace`

#### Methods

##### `available_neuron()`

Returns a new neuron instance for connection.

**Parameters:** None

**Returns:** Neuron - New neuron instance

**Example:**
```python
space = ExtraCellularSpace()
new_neuron = space.available_neuron()
```

**Location:** extracellularspace.py:5-6

---

## Logger

**File:** `logger.py`

Simple logging utility.

### Module Variables

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `output_log` | bool | False | Enable/disable logging |

### Functions

##### `log(message)`

Prints message if logging is enabled.

**Parameters:**
- `message` (str): Message to log

**Returns:** None

**Example:**
```python
import logger
logger.output_log = True
logger.log("Neuron fired")  # Prints message
```

**Location:** logger.py:3-5

---

## TimeUtils

**File:** `timeutils.py`

Threading utilities for timed callbacks.

### Class: `ThreadJob`

Thread-based job scheduler.

#### Methods

##### `__init__(callback, event, interval)`

Creates thread job instance.

**Parameters:**
- `callback` (function): Function to call
- `event` (threading.Event): Control event
- `interval` (float): Interval in seconds

**Location:** timeutils.py:4-16

##### `run()`

Runs callback at intervals until event is set.

**Location:** timeutils.py:18-20

---

### Functions

##### `set_interval(func, sec)`

Recursively schedules function calls.

**Parameters:**
- `func` (function): Function to call
- `sec` (float): Interval in seconds

**Returns:** threading.Timer - Timer instance

**Example:**
```python
def my_function():
    print("Called every 2 seconds")

timer = set_interval(my_function, 2)
# Stop with: timer.cancel()
```

**Location:** timeutils.py:22-28

---

## Complete Example

```python
import neuron
import logger

# Enable logging
logger.output_log = True

# Create neurons
input_neuron = neuron.Neuron(layer=1)
output_neuron = neuron.Neuron(layer=2)

# Form connection
input_neuron.axon.form_synapse(output_neuron.soma, None)

# Trigger signal propagation
input_neuron.fire()
# Logs:
# - "creating neuron X on layer 1"
# - "creating neuron Y on layer 2"
# - "creating synapse between X and Y"
# - "Trying to trigger AP on X with psp ..."
# - "ACTION POTENTIAL TRIGGERED by neuron X from layer 1"
# - "receptors active: ... and available: ..."
# - "clearing: ..."
# - "dissipated ... after ... seconds"
```

---

## Notes

- All voltage values are in millivolts (mV)
- All concentrations are in millimolar (mM)
- All times are in seconds unless specified
- Most classes use instance variables (not class variables) despite class-level declarations
