import math
import time

import pygame
from cakgyro.gyro import read_data
import sys

# Ekran boyutunu tanımlayın
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 640

CAMERA_WIDTH = 200
CAMERA_HEIGHT = 200

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Cakabey v0.0.6")
icon = pygame.image.load("C:/Users/phory/Desktop/cakabey/cakabey/src/icon.jpeg")

# İkonu ayarla
pygame.display.set_icon(icon)

# Font ayarları
fonter = pygame.font.Font('C:/Windows/Fonts/consola.ttf', 16)
font = pygame.font.Font('C:/Windows/Fonts/consola.ttf', 50)

# Gösterge fonksiyonu
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
ORANGE = (255, 213, 0)
RED = (255, 42, 0)


def draw_gauges(value1, value2):
    # Define gauge properties
    GAUGE_RADIUS = 200
    GAUGE_THICKNESS = 15
    GAUGE_COLOR = WHITE
    GAUGE_MIN = -90
    GAUGE_MAX = 90
    GAUGE_ANGLE = math.pi

    # Define gauge positions
    gauge1_rect = pygame.Rect(SCREEN_WIDTH / 4 - GAUGE_RADIUS,
                              SCREEN_HEIGHT / 2 - GAUGE_RADIUS, GAUGE_RADIUS * 2, GAUGE_RADIUS * 2)
    gauge2_rect = pygame.Rect(2.5 * SCREEN_WIDTH / 4 - GAUGE_RADIUS,
                              SCREEN_HEIGHT / 2 - GAUGE_RADIUS, GAUGE_RADIUS * 2, GAUGE_RADIUS * 2)

    # Draw gauges
    pygame.draw.arc(screen, GAUGE_COLOR, gauge1_rect, 0, GAUGE_ANGLE, GAUGE_THICKNESS)
    pygame.draw.arc(screen, GAUGE_COLOR, gauge2_rect, 0, GAUGE_ANGLE, GAUGE_THICKNESS)

    # Calculate angles
    angle1 = (value1 - GAUGE_MIN) / (GAUGE_MAX - GAUGE_MIN) * GAUGE_ANGLE
    angle2 = (value2 - GAUGE_MIN) / (GAUGE_MAX - GAUGE_MIN) * GAUGE_ANGLE

    # Calculate pointer start and end points for gauge 1
    pointer_length = GAUGE_RADIUS - GAUGE_THICKNESS / 2
    pointer_start = (SCREEN_WIDTH / 4, SCREEN_HEIGHT / 2)
    pointer_end1 = (SCREEN_WIDTH / 4 + pointer_length * math.cos(angle1),
                    SCREEN_HEIGHT / 2 - pointer_length * math.sin(angle1))

    # Calculate pointer start and end points for gauge 2
    pointer_start1 = (2.5 * SCREEN_WIDTH / 4, SCREEN_HEIGHT / 2)
    pointer_end2 = (2.5 * SCREEN_WIDTH / 4 + pointer_length * math.cos(angle2),
                    SCREEN_HEIGHT / 2 - pointer_length * math.sin(angle2))

    # Draw pointers
    pygame.draw.line(screen, ORANGE, pointer_start, pointer_end1, 8)
    pygame.draw.line(screen, ORANGE, pointer_start1, pointer_end2, 8)

    # Draw values
    value_text1 = font.render(str(value1), True, RED)
    value_text2 = font.render(str(value2), True, RED)
    value_rect1 = value_text1.get_rect(center=(SCREEN_WIDTH / 4, SCREEN_HEIGHT / 2 + GAUGE_RADIUS + 30))
    value_rect2 = value_text2.get_rect(center=(2.5 * SCREEN_WIDTH / 4, SCREEN_HEIGHT / 2 + GAUGE_RADIUS + 30))
    screen.blit(value_text1, value_rect1)
    screen.blit(value_text2, value_rect2)


def kalibrasyon():
    x_max = -180
    x_min = 180
    y_max = -90
    y_min = 91

    for i in range(1000):
        x_out = read_data()[0]
        y_out = read_data()[1]

        if x_out > x_max:
            x_max = x_out
        if x_out < x_min:
            x_min = x_out
        if y_out > y_max:
            y_max = y_out
        if y_out < y_min:
            y_min = y_out

        time.sleep(0.001)

    x_offset = (x_max + x_min) / 2
    y_offset = (y_max + y_min) / 2

    return x_offset, y_offset


def gui():
    first_data = [0, 0]
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        serialData = read_data()
        if first_data == [0, 0]:
            first_data = read_data()
            time.sleep(5)
        #else:
            # x_off, y_off = kalibrasyon()

        print(serialData)
        x_off = 0
        y_off = 0
        print(x_off, y_off)

        screen.fill((0, 0, 0))

        draw_gauges(serialData[0] - x_off, serialData[1] - y_off)

        # Yazı alanını çiz
        text_rect_width = 200
        text_rect_height = SCREEN_HEIGHT

        # Yazı alanının konumu
        text_rect_x = SCREEN_WIDTH - text_rect_width
        text_rect_y = 0

        # Yazı rengi ve fontu
        text_color = (51, 255, 51)
        text_font = pygame.font.Font('C:/Windows/Fonts/consola.ttf', 16)

        # Yazı alanını çiz
        text_rect = pygame.Rect(text_rect_x, text_rect_y, text_rect_width, text_rect_height)
        pygame.draw.rect(screen, (0, 0, 0), text_rect)

        text_list = ["x", "y", "X Offset", "Y Offset"]
        textArr = [serialData[0], serialData[1], x_off, y_off, 3]

        for i, text in enumerate(text_list):
            text_surface = text_font.render(f"{text}: {textArr[i]}", True, text_color)
            text_rect = text_surface.get_rect()
            text_rect.topleft = (text_rect_x + 10, text_rect_y + 10 + 20 * i)
            screen.blit(text_surface, text_rect)

        pygame.display.flip()

