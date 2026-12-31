import pygame
import random
import math

class Menu:
    def __init__(self,difficulty=0,time_limit=1000):
        self.title='Blick'
        self.hint='- Enter to Start\n- Esc to close window\n- to adjust difficulty, use A and D keys\n- to adjust timer, use W and S keys'
        self.running = True
        self.difficulty = difficulty
        self.time_limit = time_limit
        self.INPUT_MAP = {pygame.K_ESCAPE:self.quit,pygame.K_RETURN:self.game}


    def event_handler(self,events):
        for event in events:
            if event.type==pygame.KEYDOWN and event.key in self.INPUT_MAP:
                return self.INPUT_MAP[event.key]()
            elif event.type==pygame.KEYDOWN and (event.key==pygame.K_a or event.key==pygame.K_LEFT):
                return self.set_difficulty(False)
            elif event.type==pygame.KEYDOWN and (event.key==pygame.K_d or event.key==pygame.K_RIGHT):
                return self.set_difficulty(True)
            elif event.type==pygame.KEYDOWN and (event.key==pygame.K_s or event.key==pygame.K_DOWN):
                return self.set_time_limit(False)
            elif event.type==pygame.KEYDOWN and (event.key==pygame.K_w or event.key==pygame.K_UP):
                return self.set_time_limit(True)
            elif event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE:
                return self.quit()
        return ['MENU',{}]

    def render(self,screen):
        title_font = pygame.font.SysFont(None,64)
        title_image = title_font.render(self.title,True,(255,255,255),bgcolor=(0,0,0))

        hint_font = pygame.font.SysFont(None,40)
        hint_image = hint_font.render(self.hint,True,(240,240,240),bgcolor=(0,0,0))

        difficulty_image = hint_font.render(f'Difficulty:{self.difficulty}',True,(240,240,240),bgcolor=(0,0,0))
        timer_image = hint_font.render(f'Timer:{self.time_limit/1000}s',True,(240,240,240),bgcolor=(0,0,0))

        pygame.Surface.fill(screen,(0,0,0))
        screen.blit(title_image,((screen.width-title_image.width)*0.5,(screen.height-title_image.height)*0.2))
        screen.blit(hint_image,((screen.width-hint_image.width)*0.5,(screen.height-hint_image.height)*0.7))
        screen.blit(difficulty_image,(0,0))
        screen.blit(timer_image,(0,40))

    def set_time_limit(self,increase):
        if increase:
            if self.time_limit == 500:
                self.time_limit = 1000
            elif self.time_limit < 5000:
                self.time_limit += 1000
            elif self.time_limit == 5000:
                self.time_limit = 500
        elif not increase:
            if self.time_limit > 1000:
                self.time_limit -= 1000
            elif self.time_limit == 1000:
                self.time_limit = 500
            elif self.time_limit == 500:
                self.time_limit = 5000
        return ['MENU',{}]

    def set_difficulty(self,increase):
        if increase and self.difficulty < 60:
            self.difficulty += 1
        elif not increase and self.difficulty > 0:
            self.difficulty -= 1
        elif increase and self.difficulty == 60:
            self.difficulty = 0
        elif not increase and self.difficulty == 0:
            self.difficulty = 60
        return ['MENU',{}]
    def quit(self):
        pygame.quit()
        return ['MENU',{}]
    def game(self):
        print('starting')
        return ['GAME',{}]

class Game:
    def __init__(self,difficulty=0,time_limit=1000):
        self.difficulty=difficulty
        self.time_limit=time_limit

        self.eepi = (255,255,255) 
        self.pepi = (0,0,0)
        self.center_color = None
        
        self.color_shuffle()
        
        self.colors = (self.eepi,self.pepi)
        self.extras = []
        
        self.shuffle_extras()
        
        self.whites = [pygame.K_LEFT,pygame.K_a]
        self.blacks = [pygame.K_RIGHT,pygame.K_d]
        self.start_time = 1000000*1000
        self.running=None
        self.score=0        

    def color_shuffle(self):
        self.center_color = random.choice([self.eepi,self.pepi])
    
    def render(self,screen):
        current_time = pygame.time.get_ticks()
        time_difference = current_time - self.start_time
        timerbar_width = math.floor(screen.width*(1-(time_difference/self.time_limit)))
        timerbar_surface = pygame.Surface((timerbar_width,50))

        game_surface = pygame.Surface((screen.width,screen.width))

        radios = math.floor(math.sqrt(screen.width**2/2))
        screen_center = (screen.width*0.5,screen.width*0.5)

        pygame.draw.circle(game_surface,self.center_color,screen_center,radios)

        for i in range(self.difficulty):
            thickness = math.floor(radios/(self.difficulty+1))
            pygame.draw.circle(game_surface,self.extras[i],screen_center,radios-thickness*i,thickness)

        pygame.draw.rect(timerbar_surface,(0,0,0),pygame.Rect(0,0,screen.width,50))
        pygame.draw.rect(timerbar_surface,(0,200,0),pygame.Rect(10,10,timerbar_width-20,50-20))

        screen.blit(game_surface,(0,timerbar_surface.height))
        screen.blit(timerbar_surface,(0,0))

    def scored(self):
        self.start_time = pygame.time.get_ticks()
        self.score += 1
        self.color_shuffle()
        self.shuffle_extras()


    def event_handler(self,events):
        current_time = pygame.time.get_ticks()
        time_difference = current_time - self.start_time
        if time_difference > self.time_limit:
            return self.game_over('time out')

        for event in events:
            if (event.type==pygame.KEYDOWN and event.key in self.whites) or (event.type==pygame.MOUSEBUTTONDOWN and event.button==1):
                if self.center_color==self.eepi:
                    self.scored()
                else:
                    return self.game_over('you lost')
            elif (event.type==pygame.KEYDOWN and event.key in self.blacks) or (event.type==pygame.MOUSEBUTTONDOWN and event.button==3):
                if self.center_color==self.pepi:
                    self.scored()
                else:
                    return self.game_over('you lost')
        return ['GAME',{'score':self.score,'cause':'No Failure'}]

    def shuffle_extras(self):
        extras=[]
        for i in range(self.difficulty):
            extras.append(random.choice(self.colors))
        self.extras = extras

    def game_over(self,reason):
        return ['GAMEOVER',{'score':self.score,'reason':reason}]


class GameOver:
    def __init__(self):
        self.score=0
        self.title='Game Over'
        self.hint='- Enter to restart\n- Esc to go to menu'
        self.INPUT_MAP={pygame.K_ESCAPE:self.menu,pygame.K_RETURN:self.game}
    def render(self,screen):
        title_font = pygame.font.SysFont(None,64)
        title_image = title_font.render(self.title,True,(0,0,0),bgcolor=(255,255,255))

        hint_font = pygame.font.SysFont(None,40)

        score_image=hint_font.render(f'Your score: {self.score}',True,(255,255,0),bgcolor=(0,0,0))
        hint_image = hint_font.render(self.hint,True,(15,15,15),bgcolor=(255,255,255))

        pygame.Surface.fill(screen,(255,255,255))
        screen.blit(title_image,((screen.width-title_image.width)*0.5,(screen.height-title_image.height)*0.2))
        screen.blit(score_image,((screen.width-score_image.width)*0.5,(screen.height-score_image.height)*0.5))
        screen.blit(hint_image,((screen.width-hint_image.width)*0.5,(screen.height-hint_image.height)*0.8))   
           

    def event_handler(self,events):
        for event in events:
            if event.type==pygame.KEYDOWN and event.key in self.INPUT_MAP:
                return self.INPUT_MAP[event.key]()
        return ['GAMEOVER',{}]

    def menu(self):
        return ['MENU',{}]
    def game(self):
        return ['GAME',{}]







