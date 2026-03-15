import random
WIDTH = 350
HEIGHT = 600

background = Actor('background')
car = Actor('car')
car.x = WIDTH/2
car.y = 75
truck = Actor('truck')
truck.x = 100
truck.y = 400
bus = Actor('bus')
bus.x = 300
bus.y = 400
score = 0
speed = 1

def draw():
    background.draw()
    truck.draw()
    bus.draw()
    car.draw()
    screen.draw.text(str(score), (30, 30),
                     fontsize=50, color='green')

def update():
    global score,speed
    car.x = car.x + 2
    truck.y = truck.y - speed - 3
    bus.y = bus.y - speed - 3

    if truck.y < 0:
        truck.y = HEIGHT
        bus.y = HEIGHT
        truck.x = random.randint(100, 200)
        bus.x = 150 + truck.x
        score = score + 1
        if (score % 5 == 0):
            speed = speed + 1


    if car.colliderect(truck) or car.colliderect(bus) or car.x < 0 or car.x > WIDTH:
        print('游戏失败')

        score = 0
        speed = 1
        car.x = WIDTH/2
        car.y = 75
        truck.y = HEIGHT
        truck.x = 0
        bus.y = HEIGHT
        bus.x = 300

def on_mouse_down():
    car.x = car.x - 50
