import pygame
import os

def get_joystick_data():

    os.environ["SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"] = "1"

    pygame.display.init()
    pygame.init()
    pygame.joystick.init()

    if pygame.joystick.get_count() == 0:
        return "No gamepad detected"

    gamepad = pygame.joystick.Joystick(0)
    gamepad.init()

    while True:
        pygame.event.pump()

        axes = [round(gamepad.get_axis(i), 2) for i in range(gamepad.get_numaxes())]
        buttons = [gamepad.get_button(i) for i in range(gamepad.get_numbuttons())]
        hats = [gamepad.get_hat(i) for i in range(gamepad.get_numhats())]

        data = f"Axes: {axes}\nButtons: {buttons}\nHats: {hats}\n"
        print(data)

if __name__ == "__main__":
    get_joystick_data()
