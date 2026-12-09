import pygame
import random


pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Мышка и кот')
clock = pygame.time.Clock()

player_x, player_y = 375, 275
speed = 9

coin_x = random.randint(0, 770)
coin_y = random.randint(0, 570)
score = 0
font = pygame.font.SysFont('arial', 30)
big_font = pygame.font.SysFont('arial', 60)


enemy_x, enemy_y = 50, 50
enemy_speed = 2.5
game_over = False


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
            player_x, player_y = 375, 275
            enemy_x, enemy_y = 50, 50
            coin_x = random.randint(0, 770)
            coin_y = random.randint(0, 570)
            score = 0
            game_over = False

    player_rect = pygame.Rect(player_x, player_y, 50, 50)
    coin_rect = pygame.Rect(coin_x, coin_y, 30, 30)
    enemy_rect = pygame.Rect(enemy_x, enemy_y, 40, 40)

    if not game_over:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player_x -= speed
        if keys[pygame.K_RIGHT]:
            player_x += speed
        if keys[pygame.K_UP]:
            player_y -= speed
        if keys[pygame.K_DOWN]:
            player_y += speed

        
        player_x = max(0, min(750, player_x))
        player_y = max(0, min(550, player_y))

   
        player_rect = pygame.Rect(player_x, player_y, 50, 50)

        if enemy_x < player_x:
            enemy_x += enemy_speed
        elif enemy_x > player_x:
            enemy_x -= enemy_speed

        if enemy_y < player_y:
            enemy_y += enemy_speed
        elif enemy_y > player_y:
            enemy_y -= enemy_speed

        enemy_rect = pygame.Rect(enemy_x, enemy_y, 40, 40)

        if player_rect.colliderect(coin_rect):
            score += 1
            coin_x = random.randint(0, 770)
            coin_y = random.randint(0, 570)
            coin_rect = pygame.Rect(coin_x, coin_y, 30, 30)

        if player_rect.colliderect(enemy_rect):
            game_over = True

    screen.fill((60, 45, 30))  
    pygame.draw.rect(screen, (150, 150, 160), (player_x, player_y, 50, 50))  # мышка
    pygame.draw.rect(screen, (255, 200, 60), (coin_x, coin_y, 30, 30))       # сыр
    pygame.draw.rect(screen, (230, 120, 30), (enemy_x, enemy_y, 40, 40))     # кот

    text = font.render(f'Сыр: {score}', True, (255, 255, 255))
    screen.blit(text, (15, 15))

    if game_over:
        over_text = big_font.render('Кот поймал мышку', True, (220, 50, 50))
        restart_text = font.render('Нажмите на R чтобы начать сначала', True, (255, 255, 255))
        screen.blit(over_text, over_text.get_rect(center=(400, 270)))
        screen.blit(restart_text, restart_text.get_rect(center=(400, 325)))

    pygame.display.flip()  
    clock.tick(60)

pygame.quit()