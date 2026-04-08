import pygame as pg
import math
import random

def transform_coordinates(point, zoom, xoffset, yoffset):
    return int((point[0] + xoffset)*zoom + 0.5*WIDTH), int((point[1] + yoffset)*zoom + 0.5*HEIGHT)

def screen_to_coordinates(point, zoom, xoffset, yoffset):
    return int((point[0] - 0.5*WIDTH)/zoom - xoffset), int((point[1] - 0.5*HEIGHT)/zoom - yoffset)

class Stock:
    def __init__(self, start_value, color, shares = 100, count = 0, salary = 0, bank = 0, loan = 0, dev = 0):
        self.start_value = start_value
        self.shares = shares
        self.color = color
        self.count = count
        self.salary = salary
        self.bank = bank
        self.loan = loan #2000 10%/w 5w
        self.dev = dev

    def buy(self):
        if self.shares > 0:
            self.shares -= 1
        else:
            print("last share can't be bought")

    def sell(self):
        self.shares += 1

    def execute(self):
        self.shares = self.shares + self.count
        self.count = 0

    def reset(self):
        self.count = 0

    def work(self):
        revenue = random.randint(20,120+10*self.dev)#10*random.randint(1,6) + 10*random.randint(1,6) - 20 - self.salary
        self.bank += revenue
        return revenue

    def loan_payment(self):
        self.bank -= annuity
        self.loan -= 400

    @property
    def value(self):
        return self.start_value / self.shares if self.shares > 0 else 0

    @property
    def preview(self):
        preview_value = self.start_value / (self.shares + self.count) if (self.shares + self.count) > 0 else 0
        if self.count < 0: #buying shares
            return self.count * preview_value
        else: #selling shares
            return self.count * self.value

#create shares
stocks = [
    Stock(start_value = 1000, color = (100, 100, 255)),
    Stock(start_value = 1000, color = (255, 105, 180)),
    Stock(start_value = 1000, color = (239, 0, 0)),
    Stock(start_value = 1000, color = (34, 139, 34)),
    Stock(start_value = 1000, color = (0,0,0))
]

#init values
revenue = 0
revenue_color = (100,100,100)

#display
pg.init()
pg.font.init()

#sound
pg.mixer.init()
pg.mixer.music.load('/Users/hnootebos/Desktop/11General/Code/Monopail/chaching.mp3')


#––––––––––––––––––––––––––––––––––––––––––––handles––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––

screen_size = 1
WIDTH = 960*screen_size
HEIGHT = 640*screen_size

BUTTON_WIDTH = WIDTH/11
BUTTON_HEIGHT = 5/8*BUTTON_WIDTH
SPACING = 3/8*BUTTON_WIDTH
VERT_SPACING = 1.5*BUTTON_WIDTH

font_size = BUTTON_WIDTH//2.49
myfont = pg.font.SysFont('Times New Roman', int(font_size))
buttonfont = pg.font.SysFont('Times New Roman', int(25/35*font_size))
bigfont = pg.font.SysFont('Times New Roman', int(2*font_size))
smallfont = pg.font.SysFont('Times New Roman', int(20/35*font_size))
smallerfont = pg.font.SysFont('Times New Roman', int(16/35*font_size))

zoom = 1.21
xoffset = -401
yoffset = -240
mouse_position = (0, 0)
mouse_state = (0, 0, 0)

screen = pg.display.set_mode([WIDTH, HEIGHT])
pg.display.set_caption("Monopael")

# Positioning variables
start_x = 0.08*WIDTH
y_number = 1.3*HEIGHT // 2

#color settings
red_button = (245,150,150)
green_button = (150,245,150)
blue_button = (150,150,240)
background = (255, 255, 221)
green = (0, 150, 0)
red = (150, 0, 0)

#hold button
centre = (0.8*WIDTH, 0.8*HEIGHT)
radius = WIDTH/24*screen_size
circle_color = (50,50,50)
thickness = radius/8
hold = True

#reset button
reset_pos = pg.Rect(centre[0] + 1.5*radius, centre[1] - 0.3*radius, BUTTON_WIDTH/2, BUTTON_HEIGHT/2)
reset_color = (255,100,100)

#annuity
annuity = 527.59 #excel calculated PMT(0.1, 5, 2000)

#button positions
loany =  y_number - 4*VERT_SPACING/2


#––––––––––––––––––––––––––––––––––––––––engine–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––

running = True
clock = pg.time.Clock()

while running:
    screen.fill(background)
    
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 5:  # Scroll down
            zoom /= 1.1
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 4:  # Scroll up
            zoom *= 1.1
        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:  # Left click
            mouse_pos = pg.mouse.get_pos()
            # Check buttons for each stock
            for i, stock in enumerate(stocks):
                x_pos = start_x + i * (BUTTON_WIDTH + SPACING)
                green_rect1 = pg.Rect(x_pos, y_number - VERT_SPACING/2, BUTTON_WIDTH, BUTTON_HEIGHT) #buy buttons
                red_rect1 = pg.Rect(x_pos, y_number + VERT_SPACING/2, BUTTON_WIDTH, BUTTON_HEIGHT) #sell buttons
                red_rect2 = pg.Rect(x_pos, y_number - VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4) #lower salary
                green_rect2 = pg.Rect(x_pos + WIDTH/16, y_number - VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4) #increase salary
                work_rect = pg.Rect(x_pos, y_number - 3*VERT_SPACING/2, BUTTON_WIDTH, BUTTON_HEIGHT) #work
                loan_rect = pg.Rect(x_pos, loany, BUTTON_WIDTH, BUTTON_HEIGHT) #loan
                red_rect3 = pg.Rect(x_pos - 0.2*SPACING, y_number - 2.2*VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4) #bank balance down 10
                red_rect4 = pg.Rect(x_pos - 0.1*SPACING + BUTTON_WIDTH/4, y_number - 2.2*VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4) #bank balance down 1
                green_rect3 = pg.Rect(x_pos + 0.2*SPACING + BUTTON_WIDTH - BUTTON_WIDTH/4, y_number - 2.2*VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4) #bank balance up 10
                green_rect4 = pg.Rect(x_pos + 0.1*SPACING + BUTTON_WIDTH - BUTTON_WIDTH/2, y_number - 2.2*VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4) #bank balance up 1
                if work_rect.collidepoint(mouse_pos):
                    revenue = stock.work()
                    revenue_color = stock.color
                    stock.dev += 1
                elif loan_rect.collidepoint(mouse_pos):
                    stock.loan += 2000
                elif green_rect2.collidepoint(mouse_pos):
                    stock.salary = stock.salary + 10
                elif red_rect2.collidepoint(mouse_pos):
                    stock.salary = stock.salary - 10
                elif red_rect3.collidepoint(mouse_pos):
                    stock.bank = stock.bank - 10
                elif red_rect4.collidepoint(mouse_pos):
                    stock.bank = stock.bank - 1
                elif green_rect3.collidepoint(mouse_pos):
                    stock.bank = stock.bank + 10
                elif green_rect4.collidepoint(mouse_pos):
                    stock.bank = stock.bank + 1
                if hold:
                    if green_rect1.collidepoint(mouse_pos):
                        stock.count = stock.count - 1
                    elif red_rect1.collidepoint(mouse_pos):
                        stock.count = stock.count + 1
                else:
                    if green_rect1.collidepoint(mouse_pos):
                        stock.buy()
                    elif red_rect1.collidepoint(mouse_pos):
                        stock.sell()

            #hold button
            mx, my = event.pos
            dx = mx - centre[0]
            dy = my - centre[1]
            distance = math.hypot(dx, dy)
            if distance <= radius:
                if hold:
                    hold = False
                    #execute count orders
                    pg.mixer.music.play()
                    for stock in stocks:
                        stock.execute()
                else:
                    hold = True
            #reset button
            if reset_pos.collidepoint(mouse_pos):
                for stock in stocks:
                    stock.reset()
            
    previous_mouse_state = mouse_state
    mouse_state = pg.mouse.get_pressed()
    previous_mouse_position = mouse_position
    mouse_position = pg.mouse.get_pos()
    transformed_mouse_position = screen_to_coordinates(mouse_position, zoom, xoffset, yoffset)
    transformed_previous_mouse_position = screen_to_coordinates(previous_mouse_position, zoom, xoffset, yoffset)

    # Middle mouse button drag
    if mouse_state[1]:  
        xoffset += transformed_mouse_position[0] - transformed_previous_mouse_position[0]
        yoffset += transformed_mouse_position[1] - transformed_previous_mouse_position[1]


    #––––––––––––––––––––––––––––––––––––––––––––––Visuals–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––   
    for i, stock in enumerate(stocks):
        x_pos = start_x + i * (BUTTON_WIDTH + SPACING)
                
        # buy button
        green_rect1 = pg.Rect(x_pos, y_number - VERT_SPACING/2, BUTTON_WIDTH, BUTTON_HEIGHT)
        pg.draw.rect(screen, green_button, green_rect1)
        pg.draw.rect(screen, (0,0,0), green_rect1, 2)
        text_buy1 = buttonfont.render("buy", True, (0,0,0))
        screen.blit(text_buy1, (x_pos + 0.25*BUTTON_WIDTH, y_number - VERT_SPACING/2 + 0.25*BUTTON_HEIGHT))
        
        # stock values
        value_text = myfont.render(f"${stock.value:.2f}", True, stock.color)
        text_rect = value_text.get_rect(center=(x_pos + BUTTON_WIDTH//2, y_number + 0.5*BUTTON_HEIGHT))
        screen.blit(value_text, text_rect)
        
        # sell button
        red_rect1 = pg.Rect(x_pos, y_number + VERT_SPACING/2, BUTTON_WIDTH, BUTTON_HEIGHT)
        pg.draw.rect(screen, red_button, red_rect1)
        pg.draw.rect(screen, (0,0,0), red_rect1, 2)
        text_sell1 = buttonfont.render("sell", True, (0,0,0))
        screen.blit(text_sell1, (x_pos + 0.25*BUTTON_WIDTH, y_number + VERT_SPACING/2 + 0.25*BUTTON_HEIGHT))
        
        # Shares remaining
        shares_text = myfont.render(f"{stock.shares}", True, (0,0,0))
        shares_rect = shares_text.get_rect(center=(x_pos + BUTTON_WIDTH/2, y_number + 1.3*VERT_SPACING))
        screen.blit(shares_text, shares_rect)

        #count preview
        if hold:
            if stock.count >= 0:
                txt_count = smallfont.render(f"(+{stock.count})",True, green)
            else:
                txt_count = smallfont.render(f"({stock.count})",True, red)
            preview_rect = shares_text.get_rect(center=(x_pos + BUTTON_WIDTH/2 + BUTTON_WIDTH/16, y_number + 1.6*VERT_SPACING))
            screen.blit(txt_count, preview_rect)

        #salary down
        red_rect2 = pg.Rect(x_pos, y_number - VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4)
        pg.draw.rect(screen, red_button, red_rect2)
        pg.draw.rect(screen, (0,0,0), red_rect2, 2)
        text_sell2 = smallfont.render("-", True, (0,0,0))
        screen.blit(text_sell2, (x_pos + 0.6*BUTTON_WIDTH/8, y_number - VERT_SPACING - BUTTON_HEIGHT/22))

        #salary value
        salary_text = smallfont.render(f"${stock.salary:.0f}", True, stock.color)
        salary_rect = salary_text.get_rect(center=(x_pos + BUTTON_WIDTH/2, y_number - 0.93*VERT_SPACING))
        screen.blit(salary_text, salary_rect)

        #salary up
        green_rect2 = pg.Rect(x_pos + BUTTON_WIDTH - BUTTON_WIDTH/4, y_number - VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4)
        pg.draw.rect(screen, green_button, green_rect2)
        pg.draw.rect(screen, (0,0,0), green_rect2, 2)
        text_buy2 = smallerfont.render("+", True, (0,0,0))
        screen.blit(text_buy2, (x_pos + BUTTON_WIDTH - 2.8*BUTTON_WIDTH/16, y_number - VERT_SPACING - 0.02*BUTTON_HEIGHT))

        #bank balance down
        red_rect3 = pg.Rect(x_pos - 0.2*SPACING, y_number - 2.2*VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4)
        pg.draw.rect(screen, red_button, red_rect3)
        pg.draw.rect(screen, (0,0,0), red_rect3, 2)
        sellsell_txt = smallfont.render("--", True, (0,0,0))
        screen.blit(sellsell_txt, (x_pos - 0.2*SPACING + 0.4*BUTTON_WIDTH/8, y_number - 2.2*VERT_SPACING - BUTTON_HEIGHT/22))
        red_rect4 = pg.Rect(x_pos - 0.1*SPACING + BUTTON_WIDTH/4, y_number - 2.2*VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4)
        pg.draw.rect(screen, red_button, red_rect4)
        pg.draw.rect(screen, (0,0,0), red_rect4, 2)
        screen.blit(text_sell2, (x_pos -0.1*SPACING + 0.35*BUTTON_WIDTH, y_number - 2.2*VERT_SPACING - BUTTON_HEIGHT/22))

        #bank balance
        bank_text = myfont.render(f"${stock.bank:.0f}", True, stock.color)
        bank_rect = bank_text.get_rect(center=(x_pos + BUTTON_WIDTH/2, y_number - 2.43*VERT_SPACING))
        screen.blit(bank_text, bank_rect)

        #bank balance up
        green_rect3 = pg.Rect(x_pos + 0.2*SPACING + BUTTON_WIDTH - BUTTON_WIDTH/4, y_number - 2.2*VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4)
        pg.draw.rect(screen, green_button, green_rect3)
        pg.draw.rect(screen, (0,0,0), green_rect3, 2)
        green_rect4 = pg.Rect(x_pos + 0.1*SPACING + BUTTON_WIDTH - BUTTON_WIDTH/2, y_number - 2.2*VERT_SPACING, BUTTON_WIDTH/4, BUTTON_HEIGHT/4)
        pg.draw.rect(screen, green_button, green_rect4)
        pg.draw.rect(screen, (0,0,0), green_rect4, 2)
        buybuy_txt = smallerfont.render("++", True, (0,0,0))
        screen.blit(text_buy2, (x_pos + 0.2*SPACING + BUTTON_WIDTH - 0.47*BUTTON_WIDTH, y_number - 2.2*VERT_SPACING - 0.002*BUTTON_HEIGHT))
        screen.blit(buybuy_txt, (x_pos + BUTTON_WIDTH - 2.4*BUTTON_WIDTH/16, y_number - 2.2*VERT_SPACING - 0.002*BUTTON_HEIGHT))

        #work buttons
        work_rect = pg.Rect(x_pos, y_number - 3*VERT_SPACING/2, BUTTON_WIDTH, BUTTON_HEIGHT)
        pg.draw.rect(screen, blue_button, work_rect)
        pg.draw.rect(screen, (0,0,0), work_rect, 2)
        text_work = buttonfont.render("work", True, (0,0,0))
        screen.blit(text_work, (x_pos + 0.25*BUTTON_WIDTH, y_number - 3*VERT_SPACING/2 + 0.25*BUTTON_HEIGHT))

        #loan buttons
        loan_rect = pg.Rect(x_pos, loany, BUTTON_WIDTH, BUTTON_HEIGHT)
        pg.draw.rect(screen, blue_button, loan_rect)
        pg.draw.rect(screen, (0,0,0), loan_rect, 2)
        text_loan = buttonfont.render("loan", True, (0,0,0))
        screen.blit(text_loan, (x_pos + 0.25*BUTTON_WIDTH, loany + 0.25*BUTTON_HEIGHT))

        #loan value
        loan_text = smallfont.render(f"${stock.loan:.0f}", True, stock.color)
        loan_rect = loan_text.get_rect(center=(x_pos + BUTTON_WIDTH/2, loany - 2.1*BUTTON_HEIGHT))
        screen.blit(loan_text, loan_rect)

    #hold button
    if hold:
        pg.draw.circle(screen, green_button, centre, radius, 0)
    else:
        pg.draw.circle(screen , red_button, centre, radius, 0)
    pg.draw.circle(screen, (0,0,0), centre, radius, 2)

    #reset button
    pg.draw.rect(screen, reset_color, reset_pos)
    pg.draw.rect(screen, (0,0,0), reset_pos, 2)

    #preview
    if hold:
        preview = 0
        for stock in stocks:
            preview = preview + stock.preview
        txt_preview = bigfont.render(f"${preview:.0f}", True, (0,0,0))
        screen.blit(txt_preview, (centre[0] - 1*radius, centre[1] - 4*radius))

    #work revenue
    revenue_txt = bigfont.render(f"${revenue:.0f}", True, revenue_color)
    screen.blit(revenue_txt, (centre[0] - 1*radius, centre[1] - 3*VERT_SPACING))
    
    pg.display.flip()
    clock.tick(60)

pg.quit()

#ma lenen
#bouwen
#emmissie opkoping
#divident
#salaris
