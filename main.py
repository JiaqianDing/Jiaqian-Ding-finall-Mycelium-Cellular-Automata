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

#随机生成num个网络位置，存入set中
def gen(num):
    positions = set()

    for _ in range(num):
        col = random.randrange(0,GRID_WIDTH)
        row = random.randrange(0,GRID_HEIGHT)
        positions.add((col,row)) 
    return positions
 

def draw_grid(positions):
   for position in positions:
    col,row = position
    top_left = (col * TILE_SIZE, row * TILE_SIZE)
    pygame.draw.rect(screen, YELLOW,(*top_left,TILE_SIZE,TILE_SIZE)) #画在哪，颜色（x，y，宽度，高度）

def adjust_grid(positions):
    all_neighbors =set()
    new_positions = positions.copy()

    for position in positions: 
        neighbors = get_neighbors(position)
        all_neighbors.update(neighbors) #收集邻居

    for position in all_neighbors:
        if position in positions: #如果当前位置已经有菌丝，跳过循环 
            continue

        alive_neighbors = []
        neighbors = get_neighbors(position)

        for x in neighbors:
            if x in positions:
                alive_neighbors.append(x)

        if len(alive_neighbors) == 1:  #活邻居数量等于1，有机率生长
            if random.random() < 0.15:
                new_positions.add(position)  

    return new_positions
            
def get_neighbors(pos):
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

def contract_grid(positions): #菌丝收缩
    new_positions = positions.copy()

    for position in positions:
        if position == (GRID_WIDTH // 2,GRID_HEIGHT //2): #跳过正中间的粒子
            continue

        neighbors = get_neighbors(position)
        alive_neighbors = []

        for x in neighbors:
            if x in positions:
                alive_neighbors.append(x)

        if len(alive_neighbors) <= 1:#当粒子周围的活邻居数量小于等于1，有15%机率消失（因为菌丝末端的菌丝会优先消失）
            if random.random() < 0.15:
                new_positions.remove(position)

    return new_positions

def local_growth(positions,target):
    all_neighbors = set()
    new_positions = positions.copy()

    for position in positions: #收集所有可能增长的位置
        neighbors =get_neighbors(position)
        all_neighbors.update(neighbors)
   
    for position in all_neighbors: #看这些邻居是否能增长
        if position in positions:
            continue

        neighbors = get_neighbors(position)
        alive_neighbors = []

        for x in neighbors: #如果邻居是活邻居，就加入集合
            if x in positions:
                alive_neighbors.append(x)

        col,row =position
        target_col,target_row = target

        distance = ((col - target_col)**2 + (row-target_row)**2)**0.5

        if distance <= LOCAL_RADIUS:
            if len(alive_neighbors) in [1,2,3]:
                if random.random() < LOCAL_GROWTH_RATE:
                    new_positions.add(position)

        else:
            if len(alive_neighbors) == 1:
                if random.random() < 0.15:
                    new_positions.add(position)

    return new_positions



def main():
    running = True
    positions = {(GRID_WIDTH // 2, GRID_HEIGHT // 2)} # 第一个菌丝从画面中心开始生长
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
                    positions = adjust_grid(positions)

                elif mode == "contract":
                    positions = contract_grid(positions)

                elif mode == "local":
                    x,y = pygame.mouse.get_pos()
                    target = (x // TILE_SIZE,y // TILE_SIZE)
                    positions = local_growth(positions,target)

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

                if pos in positions:
                    positions.remove(pos)
                else:
                    positions.add(pos)
                #可以切换格子状态
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE: #空格暂停
                    playing = not playing

                if event.key == pygame.K_c: #c清除
                    positions = set()
                    playing = False
                    count = 0

                if event.key == pygame.K_g:#g 随机生成
                    positions = gen(random.randrange(2,5) * GRID_WIDTH)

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
        draw_grid(positions)
        pygame.display.update()

    pygame.quit() #函数名（）=执行函数 函数名= 函数本身

if __name__ == "__main__": #启动程序
    main()
