import pygame
import random

from states import Menu, Game, GameOver 

print(' WELCOME TO BLICK THE CLICKING GAME\n Use the Left/Right Arrows or A/D keys on your keyboard or Left/Right Click on your mouse to play\n Click the leftward key/button if the centermost color is white, \n and the rightward key/button if the centermost color is black. \n Press the correct key/button to score and reset the countdown')

dim=550

pygame.init()
screen = pygame.display.set_mode((dim,dim+50))
pygame.display.set_caption('Blick')
clock = pygame.time.Clock()

score = 0
difficulty = 0

running = True

start_time=pygame.time.get_ticks()

class TimerBar():
    def __init__(self):
        self.width = dim
        self.height = 50
        self.border = 20
        self.color = (0,200,0)
        self.limit = 1000



timer_bar = TimerBar()

states = {'MENU':Menu(difficulty),'GAME':Game(difficulty),'GAMEOVER':GameOver()}
new_state = 'MENU'
current_state=states['MENU']
while running:

    events = pygame.event.get()

    if current_state!=states[new_state]:
        current_state=states[new_state]
        print(score)
        if new_state=='GAME':
            current_state.start_time=pygame.time.get_ticks()
            current_state.score=0
            current_state.color_shuffle()
            current_state.shuffle_extras()
        elif new_state=='GAMEOVER':
            current_state.score=score
        score=0
    else:
        if new_state=='MENU':
            states['GAME'].difficulty=current_state.difficulty
        elif new_state=='GAME':
            score=current_state.score

    for event in events:
        if event.type == pygame.QUIT:  
            print("quiting")
            running = False
        elif event.type==pygame.VIDEORESIZE:
            screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)

    [new_state,state] = current_state.event_handler(events,timer_bar)

    current_state.render(screen,timer_bar)

    pygame.display.flip()

    clock.tick(60)


pygame.quit()