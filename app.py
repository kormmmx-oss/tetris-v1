import pygame
import random

# 초기 설정
pygame.init()
WIDTH, HEIGHT = 300, 600
BLOCK_SIZE = 30
COLS, ROWS = WIDTH // BLOCK_SIZE, HEIGHT // BLOCK_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tetris")

clock = pygame.time.Clock()

# 색상
BLACK = (0,0,0)
CYAN = (0,255,255)
RED = (255,0,0)

# 블록 모양
SHAPES = [
    [[1,1,1,1]],
    [[1,1],[1,1]],
    [[0,1,0],[1,1,1]],
    [[1,1,0],[0,1,1]],
    [[0,1,1],[1,1,0]]
]

# 보드
board = [[0]*COLS for _ in range(ROWS)]

def new_piece():
    return random.choice(SHAPES)

piece = new_piece()
px, py = 4, 0

def draw():
    screen.fill(BLACK)

    # 보드
    for y in range(ROWS):
        for x in range(COLS):
            if board[y][x]:
                pygame.draw.rect(screen, CYAN, (x*BLOCK_SIZE, y*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

    # 현재 블록
    for y, row in enumerate(piece):
        for x, val in enumerate(row):
            if val:
                pygame.draw.rect(screen, RED, ((px+x)*BLOCK_SIZE, (py+y)*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

    pygame.display.update()

def collide(nx, ny, shape):
    for y, row in enumerate(shape):
        for x, val in enumerate(row):
            if val:
                if nx+x < 0 or nx+x >= COLS or ny+y >= ROWS:
                    return True
                if ny+y >= 0 and board[ny+y][nx+x]:
                    return True
    return False

def merge():
    global board
    for y, row in enumerate(piece):
        for x, val in enumerate(row):
            if val:
                board[py+y][px+x] = 1

def rotate(shape):
    return [list(row) for row in zip(*shape[::-1])]

def clear_lines():
    global board
    board = [row for row in board if any(cell == 0 for cell in row)]
    while len(board) < ROWS:
        board.insert(0, [0]*COLS)

fall_time = 0
fall_speed = 500

running = True
while running:
    dt = clock.tick(60)
    fall_time += dt

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                if not collide(px-1, py, piece):
                    px -= 1
            if event.key == pygame.K_RIGHT:
                if not collide(px+1, py, piece):
                    px += 1
            if event.key == pygame.K_DOWN:
                if not collide(px, py+1, piece):
                    py += 1
            if event.key == pygame.K_UP:
                new_shape = rotate(piece)
                if not collide(px, py, new_shape):
                    piece = new_shape

    # 자동 낙하
    if fall_time > fall_speed:
        if not collide(px, py+1, piece):
            py += 1
        else:
            merge()
            piece = new_piece()
            px, py = 4, 0
            clear_lines()
        fall_time = 0

    draw()

pygame.quit()
