import pygame
import random
import sounddevice as sd
import numpy as np

pygame.init()

GREY = (3,3,8)

WIDTH, HEIGHT = 800, 800
TILE_SIZE = 4 #pixels per cell
GRID_WIDTH = WIDTH // TILE_SIZE
GRID_HEIGHT = HEIGHT // TILE_SIZE
FPS = 60 #Frames Per Second
LOCAL_RADIUS = 20 #The radius of the local growth region is 20 cells
LOCAL_GROWTH_RATE = 0.5 #Growth probability for eligible cells within the mouse-controlled region

FUNCTION_MODES = {
    "Mindfulness": {
        "gradient": [
            (224,255,208),
            (145,232,190),
            (39,181,164),
            (23,111,131),
            (18,61,88)
        ],
        "growth_rate": 0.15
    },

    "Workout": {
        "gradient": [
            (255,243,189),
            (255,188,96),
            (244,117,56),
            (196,53,83),
            (112,24,62)
        ],
        "growth_rate": 0.30
    },

    "Sleep": {
        "gradient": [
            (245,221,251),
            (196,160,239),
            (134,100,206),
            (72,64,160),
            (37,32,82)
        ],
        "growth_rate": 0.05
    }
}

screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()

class AudioTracker:
    def __init__(self):
        self.volume = 0.0

        self.stream = sd.InputStream(
            channels=1,
            samplerate=44100,
            blocksize=2048,
            callback=self.audio_callback
        )

        self.stream.start()

    def audio_callback(self, indata, frames, time_info, status): #Continuously receive audio signals
        rms = float(np.sqrt(np.mean(indata ** 2))) #Calculate RMS sound intensity
        self.volume = 0.7 * self.volume + 0.3 * rms #Smooth out signals and reduce sudden fluctuations

    def read(self):
        return self.volume

    def close(self): #Release microphone resources
        self.stream.stop()
        self.stream.close()

class MyceliumCA: 
    def __init__(self):
        self.positions = {(GRID_WIDTH // 2,GRID_HEIGHT // 2)}
        self.ages = {position:0 for position in self.positions}
        self.set_function_mode("Mindfulness")

    def set_function_mode(self,mode):
        self.function_mode = mode
        self.growth_rate = FUNCTION_MODES[mode]["growth_rate"]
        self.gradient = FUNCTION_MODES[mode]["gradient"]

    def update_ages(self):
        new_ages ={}

        for position in self.positions: #Age of existing mycelium +1
            if position in self.ages:
                new_ages[position] = self.ages[position] + 1

            else:
                new_ages[position] = 0 #The age of a new existence is 0.

        self.ages = new_ages

    def get_neighbors(self,pos):
        x,y = pos
        neighbors = []
    
        for dx in[-1,0,1]:
            if x + dx < 0 or x + dx >= GRID_WIDTH: #Check grid boundaries
                continue
           
            for dy in [-1,0,1]:
                if y + dy < 0 or y + dy >= GRID_HEIGHT:
                    continue
           
                if dx == 0 and dy == 0:
                    continue

                neighbors.append((x + dx,y + dy))

        return neighbors

    def adjust_grid(self):
        all_neighbors =set()
        new_positions = self.positions.copy()

        for position in self.positions: 
            neighbors = self.get_neighbors(position)
            all_neighbors.update(neighbors) #Collecting Neighbors

        for position in all_neighbors:
            if position in self.positions: #If the current location already contains mycelium, skip the iteration
                continue

            alive_neighbors = []
            neighbors = self.get_neighbors(position)

            for x in neighbors:
                if x in self.positions:
                    alive_neighbors.append(x)

            if len(alive_neighbors) == 1:  #If the number of living neighbors is 1, there is a chance for growth
                if random.random() < self.growth_rate:
                    new_positions.add(position)  

        self.positions = new_positions
        self.update_ages()

    def contract_grid(self): #hyphal contraction
        new_positions = self.positions.copy()

        for position in self.positions:
            if position == (GRID_WIDTH // 2,GRID_HEIGHT //2): #Skip the particle in the very center
                continue

            neighbors = self.get_neighbors(position)
            alive_neighbors = []

            for x in neighbors:
                if x in self.positions:
                    alive_neighbors.append(x)

            if len(alive_neighbors) <= 2:#When a particle has one or fewer active neighbors, there is a 15% chance it will disappear (as the tips of the hyphal filaments are the first to vanish)
                if random.random() < 0.05:
                    new_positions.remove(position)
                    
        self.positions = new_positions
        self.update_ages()

    def local_growth(self, target):
        all_neighbors = set()
        new_positions = self.positions.copy()

        for position in self.positions:
            neighbors = self.get_neighbors(position)
            all_neighbors.update(neighbors)

        for position in all_neighbors:
            if position in self.positions:
                continue

            neighbors = self.get_neighbors(position)
            alive_neighbors = []

            for x in neighbors:
                if x in self.positions:
                    alive_neighbors.append(x)

            col, row = position
            target_col, target_row = target

            distance = ((col - target_col)**2 +
                        (row - target_row)**2)**0.5

            if distance <= LOCAL_RADIUS:
                if len(alive_neighbors) in [1, 2, 3]:
                    if random.random() < LOCAL_GROWTH_RATE:
                        new_positions.add(position)

            else:
                if len(alive_neighbors) == 1:
                    if random.random() < self.growth_rate:
                        new_positions.add(position)

        self.positions = new_positions
        self.update_ages()

    def gen(self,num):
        self.positions = set()

        for _ in range(num):
            col = random.randrange(0,GRID_WIDTH)
            row = random.randrange(0,GRID_HEIGHT)
            self.positions.add((col,row)) 
        self.ages = {position:0 for position in self.positions}

    def clear(self):
        self.positions = set()
        self.ages ={}

    def toggle_cell(self,pos):
        if pos in self.positions:
            self.positions.remove(pos)
            self.ages.pop(pos,None)
        
        else:
            self.positions.add(pos)
            self.ages[pos] = 0

def get_gradient_color(age,gradient):
    t = min(age/80,1)
    t = t*(len(gradient) - 1)
    index = min(int(t),len(gradient) - 2)
    
    ratio = t - index
    color1 = gradient[index]
    color2 = gradient[index + 1]

    r = int(color1[0]+(color2[0] - color1[0]) *ratio)
    g = int(color1[1]+(color2[1] - color1[1])*ratio)
    b = int(color1[2]+(color2[2] - color1[2])*ratio)

    return(r,g,b)

def draw_grid(mycelium,mode,hand_target):
    positions = mycelium.positions

    for position in positions:
        col,row = position

        x = col * TILE_SIZE + TILE_SIZE // 2
        y = row * TILE_SIZE + TILE_SIZE // 2

        age = mycelium.ages.get(position,0)
        color = get_gradient_color(age,mycelium.gradient)
        neighbors = mycelium.get_neighbors(position)
        alive_neighbors = []

        for neighbor in neighbors:
            if neighbor in positions:
                alive_neighbors.append(neighbor)

        density = len(alive_neighbors)

        if density >= 3:
            thickness = 2
        
        else:
            thickness = 1

        if mode == "local" and hand_target is not None:
            tx,ty = hand_target
            target_col = tx 
            target_row = ty 
            
            distance = (
                (col - target_col)**2 +
                (row - target_row)**2
            )**0.5

            if distance <= LOCAL_RADIUS:
                color = tuple(
                    min(255,int(c*1.5))
                    for c in color
                )

        for neighbor in alive_neighbors:
            if neighbor > position:
                nx, ny = neighbor

                end_x = nx * TILE_SIZE + TILE_SIZE // 2
                end_y = ny * TILE_SIZE + TILE_SIZE // 2

                pygame.draw.line(
                    screen,color,(x,y),(end_x,end_y),thickness)

        if age < 5:
            pygame.draw.circle(screen,mycelium.gradient[0],(x,y),1)

        elif density == 0:
            pygame.draw.circle(screen,color,(x,y),1)

def main():
    running = True
    mycelium = MyceliumCA()
    tracker = AudioTracker()
    playing = True
    count = 0
    update_freq = 15
    mode = "idle"

    while running:
        clock.tick(FPS) #.tick()：Each tick of the clock governs the pace at which the program runs
        volume = tracker.read()
        hand_target = None

        if pygame.mouse.get_pressed()[2]:
            x,y = pygame.mouse.get_pos()
            hand_target = (x // TILE_SIZE,y // TILE_SIZE)
            mode = "local"
       
        elif volume < 0.01:
            mode = "contract"

        else: 
            mode = "expand"

        if playing and mode!="idle": # When does the Game of Life update to the next generation of cells
            count += 1

            if count >= update_freq:
                count = 0

                if mode == "expand":
                    factor = 0.3 if volume < 0.1 else 2.0
                    mycelium.growth_rate = FUNCTION_MODES[mycelium.function_mode]["growth_rate"] * factor
                    mycelium.adjust_grid()

                elif mode == "contract":
                    mycelium.contract_grid()

                elif mode == "local":
                    mycelium.local_growth(hand_target)

        pygame.display.set_caption(
            f"MycoPi | {mycelium.function_mode} | "
            f"{mode if playing else 'Paused'} | "
            f"Volume: {volume:.4f}"
        )
        
        for event in pygame.event.get(): #Retrieve all currently occurring events
            if event.type == pygame.QUIT:
                running = False
        
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: #Get the pixel coordinates of the mouse within the current window
                x,y = pygame.mouse.get_pos()
                col = x // TILE_SIZE
                row = y // TILE_SIZE
                pos = (col,row)
                mycelium.toggle_cell(pos)
            
            if event.type == pygame.KEYDOWN:
                if event.key ==pygame.K_SPACE: #Space to pause
                    playing = not playing

                if event.key == pygame.K_c: #clear all cells and pause
                    mycelium.clear()
                    playing = False
                    count = 0

                if event.key == pygame.K_g:#g random
                    mycelium.gen(random.randrange(2,5) * GRID_WIDTH)

                if event.key == pygame.K_1:
                    mycelium.set_function_mode("Mindfulness")

                if event.key == pygame.K_2:
                    mycelium.set_function_mode("Workout")

                if event.key == pygame.K_3:
                     mycelium.set_function_mode("Sleep")
             
        screen.fill(GREY)
        draw_grid(mycelium,mode,hand_target)
        pygame.display.update()
    
    # Release microphone and display resources
    tracker.close()
    pygame.quit()

if __name__ == "__main__": #Launch Program
    main()