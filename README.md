# Jiaqian-Ding-finall-Mycelium-Cellular-Automata

## 1. Title —— MycoPi: Sound-Driven Mycelium Cellular Automata

A generative cellular automaton exploring mycelium growth, emergent behavior and interactive environmental signals.

## 2. Introduction

[View the original MycoPi portfolio (PDF)](assets/Mycopi.pdf)

This project is inspired by my previous project, MycoPi. It aims to explore the possibility of combining cellular automata with the growth of mycelium networks.

<img src="assets/mycopi_cover.png" width="800">

In MycoPi, I researched the growth patterns, behaviour and survival strategies of slime mould to explore the relationship between biological networks, human society and healthy lifestyles. Then I designed an Apple Watch app that can turn people's health data into virtual mycelium networks.


<p align="center">
  <img src="assets/mycopi_mapping.png" width="48%">
  <img src="assets/mycopi_watch_ui.png" width="48%">
</p>

Based on the previous research, this project transforms the original data visualisation concept into a computational system capable of real-time interaction, autonomous generation and continuous evolution.

I use Python to build a cellular automaton and capture real-time audio signals through a microphone. Different sound intensities are mapped to the expansion speed and contraction of the mycelium network. At the same time, users can control local nutrient distribution through mouse interaction, influencing the density and growth of specific regions.

<img src="assets/mycopi_interaction.jpg" width="800">

At the same time, I keep the three functional modes from the original MycoPi project: Mindfulness, Workout and Sleep. I use different growth probabilities and age-based color gradients to represent different health states. The current prototype uses the keyboard to switch between modes rather than directly using real health data.

<img src="assets/mycopi_visual_translation.png" width="800">

Through the abstraction of biological behavior, the iteration of local rules and real-time signal mapping, this project aims to explore how simple computational rules can generate complex emergent behavior. It also explores the possibility of humans and generative systems creating forms together.

## 3. Background

### 3.1 Previous Design Research — MycoPi

In the previous MycoPi project, to better understand the growth patterns, behavior and survival strategies of slime mould, I chose Physarum polycephalum as my research subject. I conducted three five-day observational experiments using water conditions, food distribution and food types as variables.

<img src="assets/mycopi_experiment.png" width="800">

**Research Findings**

-  Water conditions affect the expansion and contraction of slime mould.
- Food distribution affects the growth direction, local density and connection structure of the network.
- Different food conditions affect the growth preference and extent of expansion of slime mould.

Based on these observations, I abstracted biological responses to environmental conditions, resource selection and network formation into local rules and adjustable parameters for the cellular automaton.

### 3.2 Biological Inspiration

**Tip Growth**

Mycelium expands its network through tip extension and branching. This characteristic inspired the branching growth rules in the cellular automaton.

<img src="assets/Tip Growth.jpeg" width="800">

**Network Hierarchy**

Biological networks have structures with different thicknesses and levels of connectivity. This characteristic inspired the design of line thickness based on cell connectivity density.

<img src="assets/Network Hierarchy.jpeg" width="800">

**Nutrient Concentration**

The response of biological networks to local resource conditions inspired the design of a movable virtual nutrient region. This allows users to influence the local growth of the network.

<img src="assets/Nutrient Concentration.jpeg" width="800">

Slime mould and fungal mycelium belong to different biological systems. This project draws inspiration from the network formation, branching structures and environmental responses of both, rather than creating a strict biological simulation.

### 3.3 Cellular Automata Foundation

This project is inspired by Conway's Game of Life, developed by John Conway. The Game of Life generates complex emergent behavior through a two-dimensional grid, cell states and the repeated iteration of eight-neighbour rules.

In the early stages of development, I used Pygame to implement a basic version of the Game of Life to understand the grid system, neighbour detection, state updates and the program loop.

Tutorial: [Conway's Game of Life — Python Tutorial](https://youtu.be/HTfwhmHVpqM?si=iI5CwWVRXC0LUMrj)

To achieve continuous growth of the biological network, I added probabilistic growth, real-time interaction and cell age attributes to the traditional Game of Life.

<img src="assets/compare_table.png" width="800">

### 3.4 Programmatic Approaches and Related Works

**Physarum Network Research — Tero et al., 2010**

The paper *Rules for Biologically Inspired Adaptive Network Design* explores the relationship between slime mould networks and adaptive network design.

This project draws inspiration from the concepts of resource distribution and network formation, simplifying them into a virtual nutrient region controlled by the mouse, rather than reproducing the original network optimisation model.

Reference: Tero A, Takagi S, Saigusa T, et al. Rules for biologically inspired adaptive network design. Science, 2010, 327(5964): 439–442.

## 4. Implementation

### A. System Architecture

<img src="assets/system.png" width="800">

The entire system is written in Python and uses object-oriented programming (OOP) to organise the signal processing and cellular automata logic.

| Module | Function |
|---|---|
| AudioTracker | Microphone capture, RMS calculation and signal smoothing |
| MyceliumCA | Cell states, growth rules, cell age and functional modes |
| get_gradient_color() | Age-based color mapping |
| draw_grid() | Network visualization |
| main() | Real-time loop and interaction control |

AudioTracker and MyceliumCA encapsulate signal processing and cell evolution logic respectively. The main() function continuously reads the processed sound intensity from AudioTracker, combines it with mouse and keyboard inputs, and maps these inputs to the behavioral parameters of MyceliumCA. The updated cell positions and ages are then passed to the visualization functions to generate the network in real time. This modular structure separates signal processing, computational behavior and visual representation.

### B. Signal Processing

#### B.1 Signal Acquisition

The system uses SoundDevice to capture real-time audio signals from the microphone. The audio stream uses a single channel, a sample rate of 44,100 Hz and a block size of 2,048 samples.

```python
self.stream = sd.InputStream(
    channels=1,
    samplerate=44100,
    blocksize=2048,
    callback=self.audio_callback
)

self.stream.start()
```

#### B.2 Signal Processing

The system uses NumPy to calculate the root mean square (RMS) of the audio signal to represent its intensity.

```python
rms = float(np.sqrt(np.mean(indata ** 2)))
```

To reduce sudden fluctuations in the audio signal, I apply exponential smoothing to make the interaction more stable.

```python
self.volume = 0.7 * self.volume + 0.3 * rms
```

#### B.3 Feature Extraction

The system extracts sound intensity from the processed audio signal and divides it into three states using two thresholds.

| Sound State | Smoothed RMS | Network Behavior |
|---|---|---|
| Silence | Below 0.01 | Contraction |
| Normal Sound | 0.01 to below 0.1 | Slow expansion |
| Loud Sound | 0.1 or above | Fast expansion |

These thresholds were selected through microphone testing and observation of different sound intensities.

During microphone calibration, I observed the following approximate RMS values under different sound conditions.

| Sound Condition | Approximate Smoothed RMS |
|---|---:|
| Silence | 0.002 |
| Quiet speech | 0.04 |
| Normal speech | 0.05 |
| Loud sound | 0.20 |

Based on these observations, I selected 0.01 and 0.1 as the thresholds for distinguishing silence, normal sound and loud sound. These values are specific to the testing environment and may vary depending on microphone sensitivity and background noise.

#### B.4 Streaming Pipeline

The audio callback continuously processes incoming audio data, while the main loop reads the latest smoothed sound intensity.

```python
volume = tracker.read()
```

Microphone Input → RMS Calculation → Signal Smoothing → Sound Intensity Mapping → Cellular Automata Update → Real-time Visualization

The main loop targets a frame rate of 60 FPS, while the cellular automaton is updated once every 15 frames when the simulation is running. Under the target frame rate, this corresponds to approximately four simulation updates per second. Separating the rendering frequency from the simulation update frequency allows the network to evolve at an observable pace while maintaining responsive interaction.

### C. Cellular Automata

#### C.1 Grid

The system uses an 800 × 800 pixel window. Each cell occupies 4 × 4 pixels, forming a 200 × 200 two-dimensional grid.

```python
WIDTH, HEIGHT = 800, 800
TILE_SIZE = 4

GRID_WIDTH = WIDTH // TILE_SIZE
GRID_HEIGHT = HEIGHT // TILE_SIZE
```

When the program starts, a living cell is created at the center of the grid as the starting point for growth.

#### C.2 Cell State

A set is used to store the coordinates of living cells, and a dictionary is used to record cell ages.

```python
self.positions = {(GRID_WIDTH // 2, GRID_HEIGHT // 2)}
self.ages = {position: 0 for position in self.positions}
```

| State | Description |
|---|---|
| Alive | Coordinates exist in positions |
| Dead | Coordinates do not exist in positions |
| Age | Number of age updates a living cell has undergone |
| Position | Two-dimensional grid coordinates of the cell |

#### C.3 Neighbourhood

The system uses the Moore neighborhood, which consists of the eight neighboring positions around each cell.

```python
for dx in [-1, 0, 1]:
    for dy in [-1, 0, 1]:
        if dx == 0 and dy == 0:
            continue
        neighbors.append((x + dx, y + dy))
```

Boundary checks are used to limit the growth area. The number of living neighbors is then calculated by checking whether their coordinates exist in `self.positions`.

#### C.4 Growth Rules

<img src="assets/Rule.png" width="800">

**Rule 01 — Expansion**

An empty cell with exactly one living neighbor has a certain probability of becoming a living cell, forming a branching structure that extends outwards.

```python
if len(alive_neighbors) == 1:
    if random.random() < self.growth_rate:
        new_positions.add(position)
```

**Rule 02 — Contraction**

Living cells other than the central seed cell with two or fewer living neighbors have a 5% probability of being removed during each contraction update. This allows the network to gradually contract from less connected regions.

```python
if len(alive_neighbors) <= 2:
    if random.random() < 0.05:
        new_positions.remove(position)
```

**Rule 03 — Local Growth**

Empty cells within the nutrient region with one, two or three living neighbors have a 50% probability of growing. By relaxing the neighbor conditions and applying a fixed local growth probability, the system allows more candidate cells to grow, encouraging the formation of denser local network structures.

```python
if distance <= LOCAL_RADIUS:
    if len(alive_neighbors) in [1, 2, 3]:
        if random.random() < LOCAL_GROWTH_RATE:
            new_positions.add(position)
```

Empty cells outside the nutrient region still follow the regular growth rules.

#### C.5 Cell Age and Colour Interpolation

Each time the ages are updated, the age of each existing cell increases by one, and newly generated cells start with an age of zero.

```python
if position in self.ages:
    new_ages[position] = self.ages[position] + 1
else:
    new_ages[position] = 0
```

Linear interpolation is used to calculate the color corresponding to each cell's age, allowing the network to transition smoothly between five predefined colors.

```python
r = int(color1[0] + (color2[0] - color1[0]) * ratio)
g = int(color1[1] + (color2[1] - color1[1]) * ratio)
b = int(color1[2] + (color2[2] - color1[2]) * ratio)
```

This dynamic color mapping can represent the growth history of the network itself, rather than a predefined spatial gradient.

<img src="assets/color.png" width="800">

#### C.6 Network Hierarchy

The thickness of the network connection lines is controlled by the number of living neighbors.

```python
density = len(alive_neighbors)

if density >= 3:
    thickness = 2
else:
    thickness = 1
```

Visual hierarchy can be formed through local connections without the need to predefine the main trunk and branches of the network.

### D. Interface Design

#### D.1 Sound-to-Behavior Mapping

Sound intensity is mapped to different network behaviors, allowing users to influence the expansion and contraction of the mycelium network through real-time audio interaction.

| Input | Network Behavior |
|---|---|
| Silence | Contraction |
| Normal Sound | Slow expansion (0.3× base growth probability) |
| Loud Sound | Fast expansion (2× base growth probability) |
| Right Mouse Button | Local growth |

```python
if mode == "expand":
    factor = 0.3 if volume < 0.1 else 2.0
    mycelium.growth_rate = FUNCTION_MODES[mycelium.function_mode]["growth_rate"] * factor
    mycelium.adjust_grid()

elif mode == "contract":
    mycelium.contract_grid()

elif mode == "local":
    mycelium.local_growth(hand_target)
```

Sound intensity controls the overall growth behavior, while mouse interaction allows users to influence specific regions of the network.

I chose sound intensity as an abstract representation of environmental stimulation. Louder sounds encourage network expansion, while silence allows the network to gradually contract. This mapping is not intended to reproduce an actual biological response to sound, but to create an intuitive relationship between human activity and generative behavior. Mouse interaction introduces an additional spatial dimension, allowing users to simulate the distribution of local resources and influence the direction and density of growth.

#### D.2 Spatial Mapping

When the right mouse button is held down, the system converts the mouse position from pixel coordinates into grid coordinates and creates a virtual nutrient region with a radius of 20 cells around this position. Mouse-controlled local growth takes priority over sound-driven behavior.

```python
if pygame.mouse.get_pressed()[2]:
    x,y = pygame.mouse.get_pos()
    hand_target = (x // TILE_SIZE,y // TILE_SIZE)
    mode = "local"
```

Euclidean distance is used to determine whether candidate cells are within this region, allowing users to shift from controlling the entire network to influencing specific local areas.

#### D.3 Functional Modes

These three functional modes continue the original MycoPi project's concept of mapping human health states to biological networks.

| Mode | Base Probability | Normal Sound | Loud Sound | Color Palette | Design Meaning |
|---|---|---|---|---|---|
| Mindfulness | 15% | 4.5% | 30% | Blue and green | Mental balance |
| Workout | 30% | 9% | 60% | Red, orange and gold | Physical activity |
| Sleep | 5% | 1.5% | 10% | Blue, purple and pink | Physical recovery |

A dictionary stores the base growth probability and color gradient of each functional mode. Users switch between modes using the number keys, while real-time sound intensity dynamically adjusts the growth probability during expansion. This creates two levels of control: predefined behavioral characteristics and real-time environmental variation.

```python
def set_function_mode(self, mode):
    self.function_mode = mode
    self.growth_rate = FUNCTION_MODES[mode]["growth_rate"]
    self.gradient = FUNCTION_MODES[mode]["gradient"]
```

## 5. Results

### 5.1 Final Interactive System

The final system achieves real-time mycelium network generation through sound and mouse interaction. Different sound intensities influence the expansion and contraction of the network, while mouse interaction stimulates local growth. Users can also switch between three functional modes using the keyboard.

- **1:** Mindfulness.
- **2:** Workout.
- **3:** Sleep.
- **Space:** Pause or resume the simulation.
- **C:** Clear all cells and pause the simulation.
- **G:** Randomly generate living cells.
- **Silence:** Gradual contraction.
- **Normal Sound:** Slow expansion.
- **Loud Sound:** Fast expansion.
- **Left Mouse Button:** Add or remove a living cell.
- **Right Mouse Button (Hold):** Stimulate local growth.

### Demonstration Video

[Watch the Real-time Demonstration](assets/Final_video.mp4)

<img src="assets/Finall_01.png" width="800">

<img src="assets/Finall_02.png" width="800">

<img src="assets/Finall_03.png" width="800">


### 5.2 Growth Probability Experiment

During the earlier development stage, I conducted a comparative experiment on the three functional modes to observe how different base growth probabilities influence network morphology. These experiments informed the parameter design of the final sound-driven system.

| Functional Mode | Growth Probability | Observation |
|---|---:|---|
| Mindfulness | 0.15 | Moderate expansion, forming a relatively balanced branching network |
| Workout | 0.30 | Wider expansion, forming a more complex branching structure |
| Sleep | 0.05 | Limited expansion, forming a relatively simple network structure |

<p align="center">
  <img src="assets/experiment_mindfulness.png" width="32%">
  <img src="assets/experiment_workout.png" width="32%">
  <img src="assets/experiment_sleep.png" width="32%">
</p>

As the growth process is probabilistic, these results provide a qualitative comparison of network morphology rather than an exact quantitative measurement of growth speed.

### 5.3 Real-time Interaction Test

The final system was tested under different sound conditions and mouse interactions to evaluate the relationship between input signals and network behavior.

| Input Condition | Observed Behavior |
|---|---|
| Silence | Gradual contraction of less connected cells |
| Normal sound | Slow expansion of the branching network |
| Loud sound | Increased expansion and generation of new cells |
| Right mouse button | Increased local network density near existing cells |
| Functional mode switching | Changes in growth probability and color gradients |

The interaction allows users to influence the overall behavior of the network without directly determining the position of every new cell. The final morphology emerges from the repeated application of local rules and probabilistic decisions.

## 6. Reflection

### 6.1 Critical Evaluation

This project successfully transforms the visual concept of biological networks from the previous MycoPi project into a computational generative system with real-time interaction capabilities.

Compared with the original data visualization design, the network morphology of the current system no longer relies entirely on predefined images. Instead, it is generated by computational rules and user behavior together.

The combination of sound and mouse interaction allows users to influence both the overall growth behavior and local network morphology, while probabilistic rules maintain the unpredictability of the generative system.

One of the most significant outcomes of this project is the balance between user control and emergent behavior. Although users can influence growth probabilities, behavioral modes and local nutrient distribution, they cannot fully predict the resulting network morphology. Complex global structures emerge from simple local rules rather than predefined forms. This demonstrates how controlled variation and randomness can coexist within a computational design system.

### 6.2 Limitations

- Background noise and microphone sensitivity may affect the accuracy of sound intensity detection.
- The current system uses fixed thresholds to classify sound intensity into three states: silence, normal sound and loud sound. This simplified classification limits the precision of sound detection and the system's ability to respond to subtle changes in sound intensity.
- The three health-related modes are currently switched using the keyboard and are not yet connected to real human health data.
- As the network becomes larger, the increasing number of cells may affect computational performance.

### 6.3 Future Development

In the future, I hope to improve the accuracy and environmental adaptability of audio signal processing and develop a more precise and continuous mapping between sound intensity and mycelium growth. This would allow the network to respond more sensitively to subtle changes in sound. I also hope to explore the integration of real-time health data from smartwatches, allowing the generative network to respond more accurately to human health conditions.

### 6.4 Personal Learning

Through this project, I not only learned and implemented the basic version of Conway's Game of Life, but also gained a deeper understanding of object-oriented programming in Python, sets and dictionaries, local rules, probability calculations, real-time signal processing and emergent behavior. I also learned how to capture real-time audio signals, calculate RMS sound intensity, smooth signals and map numerical features to computational behavior.

I combined coding with my art project, using Python to gradually develop a simple particle effect into a mycelium-like visual effect.

This project changed my understanding of coding. Coding is not only a tool to realize design ideas, but also a design method for exploring and creating new forms. In my future design practice, I hope to continue exploring the connections between biology, computational technology and interaction design.

### AI Assistance

During the development of this project, I used ChatGPT (OpenAI) as a learning and technical support tool to help me understand how to gradually develop a basic cellular automaton into a mycelium-inspired generative system. It provided guidance on modifying local growth rules, adjusting parameters, processing audio signals and implementing interactive signal mapping.

In this report, generative AI was also used to create the illustrations for Rules 1–3, the system architecture diagram and the comparison table. The system architecture diagram and comparison table were subsequently edited and refined by me in Figma.
