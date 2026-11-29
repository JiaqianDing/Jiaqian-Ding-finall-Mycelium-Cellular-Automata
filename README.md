# Jiaqian-Ding-finall-Mycelium-Cellular-Automata

## 1. Title —— MycoPi: Gesture-Driven Mycelium Cellular Automata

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

I use Python to build a cellular automaton and use OpenCV and MediaPipe to capture the user's hand movements. Different gestures are then mapped to the network's expansion, contraction and local growth behaviours.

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

This project draws inspiration from the concepts of resource distribution and network formation, simplifying them into a virtual nutrient region controlled by the index finger, rather than reproducing the original network optimisation model.

Reference: Tero A, Takagi S, Saigusa T, et al. Rules for biologically inspired adaptive network design. Science, 2010, 327(5964): 439–442.

**MediaPipe Hand Landmarker — Google**

This project uses MediaPipe Hand Landmarker to detect hand landmarks. I developed my own gesture recognition rules based on the landmark coordinates to achieve real-time interaction between human movements and the generative system.

Reference: [Google — MediaPipe Hand Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker)

## 4. Implementation

### A. System Architecture

<img src="assets/system.png" width="800">

The entire system is written in Python and uses object-oriented programming (OOP) to organise the signal processing and cellular automata logic.

| Module | Function |
|---|---|
| HandTracker | Camera capture, hand tracking and gesture recognition |
| MyceliumCA | Cell states, growth rules, cell age and functional modes |
| get_gradient_color() | Age-based color mapping |
| draw_grid() | Network visualization |
| main() | Real-time loop and interaction control |

HandTracker and MyceliumCA encapsulate signal processing and cell evolution logic respectively, and work together through the main() function.

### B. Signal Processing

#### B.1 Signal Acquisition

The system uses OpenCV to capture real-time video from the camera.

```python
self.cap = cv2.VideoCapture(0)
ret, frame = self.cap.read()
```



```python
frame = cv2.flip(frame, 1)
rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
```

#### B.2 Signal Processing

The video frames are horizontally flipped and converted to a different color space before being passed to the MediaPipe model. Horizontal flipping makes the user's movements correspond more intuitively to the feedback on the screen.

<img src="assets/MediaPipe.jpeg" width="800">

MediaPipe detects 21 landmarks on the hand. By comparing the vertical coordinates of the fingertips and finger joints, the system can determine whether the four fingers are extended when they are pointing roughly upwards.

```python
index = hand[8].y < hand[6].y
middle = hand[12].y < hand[10].y
ring = hand[16].y < hand[14].y
pinky = hand[20].y < hand[18].y
```

#### B.3 Feature Extraction

The system extracts two main features from the video signal:

- **Finger Extension State:** Used to determine the gesture type.
- **Index Fingertip Position:** Used to control the location of local growth.

<img src="assets/gesture.png" width="800">

#### B.4 Streaming Pipeline

The main loop continuously obtains the latest gesture and index fingertip coordinates.

```python
gesture, hand_target = tracker.read()
mode = gesture
```

Camera Frame → Hand Landmarks → Gesture + Fingertip Position → Cellular Automata Update → Real-time Visualisation

The update frequency of the cellular automaton is controlled via `count` and `update_freq`, allowing the network to evolve continuously at an observable pace.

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

**Rule 01 — Expansion**

An empty cell with exactly one living neighbor has a certain probability of becoming a living cell, forming a branching structure that extends outwards.

```python
if len(alive_neighbors) == 1:
    if random.random() < self.growth_rate:
        new_positions.add(position)
```

<img src="assets/Rule1.png" width="800">

**Rule 02 — Contraction**

Living cells outside the center with one or fewer living neighbors have a 15% probability of being removed. This allows the network to contract primarily from its less connected tips.

```python
if len(alive_neighbors) <= 1:
    if random.random() < 0.15:
        new_positions.remove(position)
```

<img src="assets/Rule2.png" width="800">

**Rule 03 — Local Growth**

Empty cells within the nutrient region with one, two or three living neighbors have a 50% probability of growing. By increasing the growth probability and relaxing the neighbor conditions, the local network can form a denser structure.

```python
if distance <= LOCAL_RADIUS:
    if len(alive_neighbors) in [1, 2, 3]:
        if random.random() < LOCAL_GROWTH_RATE:
            new_positions.add(position)
```

<img src="assets/Rule3.png" width="800">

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

#### D.1 Gesture-to-Behaviour Mapping

Intuitive physical movements are mapped to network behavior, allowing users to directly participate in the generative process.

| Gesture | Behaviour |
|---|---|
| Open Palm | Expansion |
| Closed Fist | Contraction |
| Pointing | Local Growth |
| No Valid Gesture | Idle |

```python
if mode == "expand":
    mycelium.adjust_grid()

elif mode == "contract":
    mycelium.contract_grid()

elif mode == "local" and hand_target is not None:
    x, y = hand_target

    target = (
        int(x * GRID_WIDTH),
        int(y * GRID_HEIGHT)
    )

    mycelium.local_growth(target)
```

#### D.2 Spatial Mapping

MediaPipe obtains the position of the index fingertip, and the system creates a virtual nutrient region with a radius of 20 cells around this position.

Euclidean distance is used to determine whether candidate cells are within this region, allowing users to shift from controlling the entire network to influencing specific local areas.

#### D.3 Functional Modes

These three functional modes continue the original MycoPi project's concept of mapping human health states to biological networks.

| Mode | Growth Probability | Color Palette | Design Meaning |
|---|---|---|---|
| Mindfulness | 0.15 | Blue and green | Mental balance |
| Workout | 0.30 | Red, orange and gold | Physical activity |
| Sleep | 0.05 | Blue, purple and pink | Physical recovery |

A dictionary is used to store the parameters of each mode, and the number keys on the keyboard are used to switch between modes.

```python
def set_function_mode(self, mode):
    self.function_mode = mode
    self.growth_rate = FUNCTION_MODES[mode]["growth_rate"]
    self.gradient = FUNCTION_MODES[mode]["gradient"]
```

## 5. Results

### 5.1 Final Interactive System

The final system achieves mycelium network generation based on real-time gesture input. Users can control the network's expansion, contraction and local growth by opening their palms, making a fist and moving their index fingers. They can also use the keyboard to switch between different functional modes.

- **1:** Mindfulness

- **2:**  Workout

- **3:** Sleep

- **Space:** Pause or resume the simulation.

- **C:** Clear all cells and pause the simulation.

- **G:** Randomly generate living cells.

### Demonstration Video

[Watch the Real-time Demonstration](assets/Final_video.mp4)

Due to memory limitations, I can only upload videos at 3x speed.

<img src="assets/Finall_01.png" width="800">

<img src="assets/Finall_02.png" width="800">

<img src="assets/Finall_03.png" width="800">


### 5.2 Growth Probability Experiment

To observe the influence of growth probability on network morphology, I conducted a comparative experiment on the three functional modes.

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

## 6. Reflection

### 6.1 Critical Evaluation

This project successfully transforms the visual concept of biological networks from the previous MycoPi project into a computational generative system with real-time interaction capabilities.

Compared with the original data visualization design, the network morphology of the current system no longer relies entirely on predefined images. Instead, it is generated by computational rules and user behavior together.

### 6.2 Limitations

- Possibly due to the camera and Pygame running simultaneously, switching modes using the keyboard is sometimes not very smooth.
- The three health-related modes are currently switched using the keyboard and are not yet connected to real human health data.
- The interaction process is relatively slow, which affects the user experience.

### 6.3 Future Development

In the future, I hope to further improve the stability of gesture recognition and explore the integration of real-time health data from smartwatches, allowing the generative network to respond more accurately to human health states.

### 6.4 Personal Learning

Through this project, I not only learned and implemented the basic Conway's Game of Life, but also gained a deeper understanding of object-oriented programming in Python, sets and dictionaries, local rules, probability calculations, real-time signal processing and emergent behavior. I also learned how to use a camera and implement gesture recognition.

I combined coding with my art project, using Python to gradually develop a simple particle effect into a mycelium-like visual effect.

This project changed my understanding of coding. Coding is not only a tool to realize design ideas, but also a design method for exploring and creating new forms. In my future design practice, I hope to continue exploring the connections between biology, computational technology and interaction design.

### AI Assistance

During the development of this project, I used ChatGPT as a learning and technical support tool to help me understand how to gradually develop a basic cellular automaton into a mycelium-inspired generative system. It provided guidance on modifying local growth rules and adjusting parameters.

In this report, generative AI was also used to create the illustrations for Rules 1–3, the system architecture diagram and the comparison table. The system architecture diagram and comparison table were subsequently edited and refined by me in Figma.
