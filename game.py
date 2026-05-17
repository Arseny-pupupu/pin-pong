from pygame import *
font.init()

window = display.set_mode((700, 700))
display.set_caption('Ping-Pong')

clock = time.Clock()

arena = Rect(20, 80, 660, 600)

line = Rect(340, 80, 20, 600)

rocket1 = Rect(50, 300, 20, 100)
rocket2 = Rect(630, 300, 20, 100)

up1 = False
down1 = False

up2 = False
down2 = False

ball = Rect(340, 340, 20, 20)
ball_move_x = 5
ball_move_y = 5

game_over = False

font1 = font.Font(None, 60)
font2 = font.Font(None, 50)
font3 = font.Font(None, 40)
font4 = font.Font(None, 30)
game_name = font1.render('Ping-Pong', True, (0, 255, 0))
player1_score = 0
player2_score = 0
player1_score_text = font2.render(str(player1_score), True, (255, 255, 255))
player2_score_text = font2.render(str(player2_score), True, (255, 255, 255))
player1_text = font3.render('PLAYER-1', True, (50, 50, 50))
player2_text = font3.render('PLAYER-2', True, (50, 50, 50))
instructions = font4.render('WASD                                SPACE - RESTART                          ARROWS', True, (50, 50, 50))

time_wait = Rect(0, 0, 10, 10)

while True:

    window.fill((0, 0, 0))
    draw.rect(window, (30, 30, 30), line)
    draw.rect(window, (0, 255, 0), arena, 3, border_radius = 5)
    draw.rect(window, (0, 255, 0), rocket1, border_radius = 5)
    draw.rect(window, (0, 255, 0), rocket2, border_radius = 5)
    draw.rect(window, (0, 255, 0), ball, border_radius = 50)
    window.blit(game_name, (252, 20))
    window.blit(player1_score_text, (100, 40))
    window.blit(player2_score_text, (580, 40))
    window.blit(player1_text, (50, 5))
    window.blit(player2_text, (525, 5))
    window.blit(instructions, (10, 683))

    for e in event.get():
        if e.type == QUIT:
            quit()
        if e.type == KEYDOWN:
            if e.key == K_w:
                up1 = True
            if e.key == K_UP:
                up2 = True
            if e.key == K_s:
                down1 = True
            if e.key == K_DOWN:
                down2 = True
            if e.key == K_SPACE and game_over:
                rocket1.y = 300
                rocket2.y = 300
                ball.x = 340
                ball.y = 340
                player1_score = 0
                player2_score = 0
                player1_score_text = font2.render(str(player1_score), True, (255, 255, 255))
                player2_score_text = font2.render(str(player2_score), True, (255, 255, 255))
                game_over = False
        if e.type == KEYUP:
            if e.key == K_w:
                up1 = False
            if e.key == K_UP:
                up2 = False
            if e.key == K_s:
                down1 = False
            if e.key == K_DOWN:
                down2 = False
    
    if not game_over:
        if up1 and rocket1.y != 90:
            rocket1.y -= 10
        if down1 and rocket1.y != 570:
            rocket1.y += 10
        if up2 and rocket2.y != 90:
            rocket2.y -= 10
        if down2 and rocket2.y != 570:
            rocket2.y += 10

        ball.y += ball_move_y
        ball.x += ball_move_x
        if ball.y == 80 or ball.y == 660:
            ball_move_y *= -1
        if ball.colliderect(rocket1) or ball.colliderect(rocket2):
            ball_move_x *= -1
        if ball.x == 20:
            ball.x = 340
            player2_score += 1
        if ball.x == 660:
            ball.x = 340
            player1_score += 1
        player1_score_text = font2.render(str(player1_score), True, (255, 255, 255))
        player2_score_text = font2.render(str(player2_score), True, (255, 255, 255))

        if player1_score == 5 or player2_score == 5:
            game_over = True

    if game_over:
        if player1_score == 5:
            player1_score_text = font3.render('WIN', True, (255, 255, 0))
            player2_score_text = font3.render('LOSE', True, (255, 0, 0))
        if player2_score == 5:
            player2_score_text = font3.render('WIN', True, (255, 255, 0))
            player1_score_text = font3.render('LOSE', True, (255, 0, 0))

    clock.tick(60)
    display.update()