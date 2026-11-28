import pygame
import random

pygame.init()

BLACK = (0,0,0)
GREY = (15,18,15)
YELLOW = (225,235,210)

WIDTH, HEIGHT = 800, 800
TILE_SIZE = 4 #每个格子的像素
GRID_WIDTH = WIDTH // TILE_SIZE
GRID_HEIGHT = HEIGHT // TILE_SIZE
FPS = 60 #Frames Per Second（每秒帧数）
LOCAL_RADIUS = 20 #局部生长区域半径是20个细胞
LOCAL_GROWTH_RATE = 0.5 #鼠标附近符合生长条件的细胞有50%概率变成活细胞

screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()

class MyceliumCA: 
    def __init__(self):
        self.positions = {(GRID_WIDTH // 2,GRID_HEIGHT // 2)}

    def get_neighbors(self,pos):
        x,y = pos
        neighbors = []
    
        for dx in[-1,0,1]:
            if x + dx < 0 or x + dx >= GRID_WIDTH: #判断粒子是否在网络内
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
            all_neighbors.update(neighbors) #收集邻居

        for position in all_neighbors:
            if position in self.positions: #如果当前位置已经有菌丝，跳过循环 
                continue

            alive_neighbors = []
            neighbors = self.get_neighbors(position)

            for x in neighbors:
                if x in self.positions:
                    alive_neighbors.append(x)

            if len(alive_neighbors) == 1:  #活邻居数量等于1，有机率生长
                if random.random() < 0.15:
                    new_positions.add(position)  

        self.positions = new_positions

    def contract_grid(self): #菌丝收缩
        new_positions = self.positions.copy()

        for position in self.positions:
            if position == (GRID_WIDTH // 2,GRID_HEIGHT //2): #跳过正中间的粒子
                continue

            neighbors = self.get_neighbors(position)
            alive_neighbors = []

            for x in neighbors:
                if x in self.positions:
                    alive_neighbors.append(x)

            if len(alive_neighbors) <= 1:#当粒子周围的活邻居数量小于等于1，有15%机率消失（因为菌丝末端的菌丝会优先消失）
                if random.random() < 0.15:
                    new_positions.remove(position)

        self.positions = new_positions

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
                    if random.random() < 0.15:
                        new_positions.add(position)

        self.positions = new_positions

        #随机生成num个网络位置，存入set中
    def gen(self,num):
        self.positions = set()

        for _ in range(num):
            col = random.randrange(0,GRID_WIDTH)
            row = random.randrange(0,GRID_HEIGHT)
            self.positions.add((col,row)) 

    def clear(self):
        self.positions = set()

    def toggel_cell(self,pos):
        if pos in self.positions:
            self.positions.remove(pos)
        else:
            self.positions.add(pos)
    

def draw_grid(positions):
   for position in positions:
    col,row = position
    top_left = (col * TILE_SIZE, row * TILE_SIZE)
    pygame.draw.rect(screen, YELLOW,(*top_left,TILE_SIZE,TILE_SIZE)) #画在哪，颜色（x，y，宽度，高度）

def main():
    running = True
    mycelium = MyceliumCA()
    playing = False
    count = 0
    update_freq = 10
    mode = "expand"

    while running:
        clock.tick(FPS) #.tick()：时钟走一次，控制程序的运行节奏

        if playing: # 生命游戏什么时候更新下一代细胞
            count += 1

            if count >= update_freq:
                count = 0

                if mode == "expand":
                    mycelium.adjust_grid()

                elif mode == "contract":
                    mycelium.contract_grid()

                elif mode == "local":
                    x,y = pygame.mouse.get_pos()
                    target = (x // TILE_SIZE,y // TILE_SIZE)
                    mycelium.local_growth(target)

        pygame.display.set_caption(mode if playing else "Paused")
        
        for event in pygame.event.get(): #获取当前发生的所有事件
            if event.type == pygame.QUIT:
                running = False
                playing = False
                count = 0
                update_freq =120


            if event.type == pygame.MOUSEBUTTONDOWN: #获取鼠标在当前窗口的像素坐标
                x,y = pygame.mouse.get_pos()
                clo = x // TILE_SIZE
                row = y // TILE_SIZE
                pos = (clo,row)
                mycelium.toggle_cell(pos)
            
            if event.type == pygame.KEYDOWN:
                if event.key ==pygame.K_SPACE: #空格暂停
                    playing = not playing

                if event.key == pygame.K_c: #c清除
                    mycelium.clear()
                    playing = False
                    count = 0

                if event.key == pygame.K_g:#g 随机生成
                    mycelium.gen(random.randrange(2,5) * GRID_WIDTH)

                if event.key == pygame.K_e: #扩散
                    mode = "expand"
                    playing = True

                if event.key == pygame.K_r: #收缩
                    mode = "contract"
                    playing =True

                if event.key == pygame.K_l: #局部生长
                    mode = "local"
                    playing = True
                        
        screen.fill(GREY)
        draw_grid(mycelium.positions)
        pygame.display.update()

    pygame.quit() #函数名（）=执行函数 函数名= 函数本身

if __name__ == "__main__": #启动程序
    main()
