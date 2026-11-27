import pygame
import random

pygame.init()

BLACK = (0,0,0)
GREY = (128,128,128)
YELLOW = (225,225,0)

WIDTH, HEIGHT = 800, 800
TILE_SIZE = 20 #每个格子的像素
GRID_WIDTH = WIDTH // TILE_SIZE
GRID_HEIGHT = HEIGHT // TILE_SIZE
FPS = 60 #Frames Per Second（每秒帧数）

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
        top_left = (col * TILE_SIZE,row * TILE_SIZE)
        pygame.draw.rect(screen,YELLOW,(*top_left,TILE_SIZE,TILE_SIZE)) #矩形左上角的坐标 矩形的宽度 矩形的高度

    for row in range(GRID_HEIGHT):
        pygame.draw.line(screen,BLACK,(0,row * TILE_SIZE),(WIDTH,row * TILE_SIZE))
        #（画在哪，颜色，起点，终点）

    for col in range(GRID_WIDTH):
        pygame.draw.line( screen, BLACK,(col * TILE_SIZE, 0),(col * TILE_SIZE, HEIGHT))

def adjust_grid(positions):
    all_neighbors = set() #创建一个集合，记录所有活细胞出现过的位置
    new_positions = set() #创建一个集合，储存下一代活细胞

    for position in positions:
        neighbors = get_neighbors(position)
        all_neighbors.update(neighbors) #收集邻居

        alive_neighbors = []

        for x in neighbors:
            if x in positions:
                alive_neighbors.append(x)

        neighbors = alive_neighbors #收集当前活邻居

        if len(neighbors)in[2, 3]:
            new_positions.add(position) #决定当前活邻居能不能活到下一代

    for position in all_neighbors:
        alive_neighbors = [] 

        neighbors = get_neighbors(position)

        for x in neighbors:
            if x in positions:
                alive_neighbors.append(x)

        if len(alive_neighbors) == 3:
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

def main():
    running = True
    positions = {(10, 10)}
    playing = False
    count = 0
    update_freq = 120


    while running:
        clock.tick(FPS) #.tick()：时钟走一次，控制程序的运行节奏

        if playing: # 生命游戏什么时候更新下一代细胞
            count += 1

            if count >= update_freq:
                count = 0
                positions = adjust_grid(positions)

        pygame.display.set_caption("Playing" if playing else "Paused")
        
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
        screen.fill(GREY)
        draw_grid(positions)
        pygame.display.update()

    pygame.quit() #函数名（）=执行函数 函数名= 函数本身

if __name__ == "__main__": #启动程序
    main()