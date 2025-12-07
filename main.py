import pygame
import random
import sys




# 初始化pygame
pygame.init()



# 屏幕尺寸
WIDTH = 1140
HEIGHT = 721
bg_img = pygame.image.load("bg.jpg")
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))  # 缩放到窗口尺寸
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("忍者躲避刀剑")

# 颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# 加载所有表情图像
player_imgs = {
    "normal": pygame.image.load("p1_normal.png").convert_alpha(),
    "left": pygame.image.load("p1_left_scared.png").convert_alpha(),
    "right": pygame.image.load("p1_right_scared.png").convert_alpha(),
    "up": pygame.image.load("p1_up_scared.png").convert_alpha()
}

# 缩放统一大小
for key in player_imgs:
    player_imgs[key] = pygame.transform.scale(player_imgs[key], (180, 260))

# 初始化当前图像和位置
player_img = player_imgs["normal"]
player_x = WIDTH // 2
player_y = HEIGHT - player_img.get_height() - 200



sword_img = pygame.Surface((20, 60))
sword_img.fill((255, 0, 0))

# 角色初始位置
player_x = WIDTH // 2
player_y = HEIGHT - player_img.get_height() - 200
player_speed = 8



# 分数
score = 0
font = pygame.font.SysFont(None, 36)

# 刀剑列表
swords = []
sword_speed = 5 + score // 300
spawn_timer = 0

# 游戏状态
game_over = False

clock = pygame.time.Clock()

while True:
    screen.blit(bg_img, (0, 0))

    if not game_over:
        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # 控制角色左右移动
        keys = pygame.key.get_pressed()

        # 默认是 normal 表情
        player_img = player_imgs["normal"]

        if keys[pygame.K_LEFT]:
            player_x -= player_speed
            player_img = player_imgs["left"]
        elif keys[pygame.K_RIGHT]:
            player_x += player_speed
            player_img = player_imgs["right"]

        # 限制角色不出屏幕
        player_x = max(0, min(WIDTH - player_img.get_width(), player_x))

        # 生成刀剑
        spawn_timer += 1
        if spawn_timer > 30:  # 每30帧生成一个
            sword_x = random.randint(0, WIDTH - sword_img.get_width())
            swords.append([sword_x, -sword_img.get_height()])
            spawn_timer = 0

        # 更新刀剑位置
        for sword in swords:
            sword[1] += sword_speed

        # 检测碰撞
        player_rect = pygame.Rect(player_x, player_y, player_img.get_width(), player_img.get_height())
        for sword in swords:
            sword_rect = pygame.Rect(sword[0], sword[1], sword_img.get_width(), sword_img.get_height())
            if player_rect.colliderect(sword_rect):
                player_img = player_imgs["up"]
                game_over = True

        # 移除掉出屏幕的刀剑
        swords = [sword for sword in swords if sword[1] < HEIGHT]

        # 画角色
        screen.blit(player_img, (player_x, player_y))
        # 画刀剑
        for sword in swords:
            screen.blit(sword_img, (sword[0], sword[1]))

        # 更新分数
        score += 1
        score_text = font.render(f"Score: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))

    else:
        # 游戏结束界面
        over_text = font.render("GAME OVER!", True, BLACK)
        screen.blit(over_text, (WIDTH//2 - over_text.get_width()//2, HEIGHT//2))
        score_text = font.render(f"FINAL SCORE: {score}", True, BLACK)
        screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 + 40))

        # 检查重启
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                # 重置游戏
                player_x = WIDTH // 2
                swords = []
                score = 0
                game_over = False

    pygame.display.flip()
    clock.tick(60)  # 60帧
