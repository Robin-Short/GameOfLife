#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jun 20 20:03:26 2020

@author: robins
"""
WIDTH = 1400
HEIGHT = 820
HORIZONTAL = 140
VERTICAL = (HORIZONTAL * 4) // 7
DEC_RATE = 0.1
RANGE = 50
DIM_SQUARE = WIDTH // HORIZONTAL
RANDOM_PERC = 0.2
POPULATION_START = 10
WATER_START = 10
DESERT_START = 10
RANDOM = False
AUTOMATIC = False
ENVIRONMENT = True
CHANGE_ENVIRONMENT = False

import numpy as np
import random as rd
import pygame

succ, fail = pygame.init()
pygame.font.init()
myfont = pygame.font.SysFont('futura', 18)

print("succ: " + str(succ) + " - fail: " + str(fail))

field = np.zeros((VERTICAL, HORIZONTAL))
population = np.zeros((VERTICAL, HORIZONTAL))
directions = [-1, 0, 1]
numIter = 0

def rdPoint(a, b, n = 1):
    l = []
    for i in range(n):
        l += [(rd.randint(1, a - 2), rd.randint(1, b - 2))]
    return tuple(l)

def refresh(field, population):
    global numIter, HORIZONTAL, VERTICAL, DIM_SQUARE
    HORIZONTAL = horizontalStart
    VERTICAL = (HORIZONTAL * 4) // 7
    DIM_SQUARE = WIDTH // HORIZONTAL
    numIter = 0
    for i in range(VERTICAL):
        for j in range(HORIZONTAL):
            field[i][j] = 0
            population[i][j] = 0
    if ENVIRONMENT:
        centersWater = np.array(rdPoint(VERTICAL, HORIZONTAL, WATER_START))
        centersDesert = np.array(rdPoint(VERTICAL, HORIZONTAL, DESERT_START))
    else:
        centersWater = np.array(())
        centersDesert = np.array(())
    populationStart = np.array(rdPoint(VERTICAL, HORIZONTAL, POPULATION_START))  
    for pop in populationStart:
        population[pop[0]][pop[1]] = 1
    if ENVIRONMENT:
        for cW in centersWater:
            field[cW[0]][cW[1]] = 100
        for cD in centersDesert:
            field[cD[0]][cD[1]] = -20
        for inter in range(RANGE):
            fieldCopy = field.copy()
            for i in range(1,VERTICAL - 1):
                for j in range(1,HORIZONTAL - 1):
                    for l in directions:
                        for k in directions:
                            ii = i + l
                            jj = j + k
                            field[i][j] += fieldCopy[ii][jj] * DEC_RATE
        minimum = np.amin(field)
        maximum = np.amax(field) - minimum
        for i in range(1,VERTICAL - 1):
            for j in range(1,HORIZONTAL - 1):
                field[i][j] -= minimum
                field[i][j] /= maximum
                field[i][j] *= 5
    else:
        for i in range(1,VERTICAL - 1):
            for j in range(1,HORIZONTAL - 1):
                field[i][j] = 1
    #print('\n\tGeography:')            
    #print(field.astype(int))
    #print('\n\tPopulation Start:')
    #print(population.astype(int))

def step(field, pop):
    global numIter 
    numIter += 1
    popCopy = pop.copy()
    for i in range(1,VERTICAL - 1):
        for j in range(1,HORIZONTAL - 1):
            count = 0
            for l in directions:
                for k in directions:
                    ii = i + l
                    jj = j + k
                    if l != 0 or k != 0:
                        count += popCopy[ii][jj]
            #print('count (' + str(i) + ',' + str(j) + ') = ' + str(count))
            if CHANGE_ENVIRONMENT:
                if count >= 3: #and pop[i][j] == 1
                    field[i][j] = max(0, field[i][j] - rd.random() * RANDOM_PERC ** 4)
                else:
                    field[i][j] = min(5, field[i][j] + rd.random() * RANDOM_PERC ** 4)                    
            if pop[i][j] == 0:
                center = 3
            else:
                center = 2.5
            if max(0, center - field[i][j]) < count < min(5, center + field[i][j]):
                pop[i][j] = 1
            else:
                pop[i][j] = 0
            if RANDOM:
                if rd.random() > 0.6:
                    pop[i][j] = 0
    #print('\n\tPopulation: Season ' + str(numIter))
    #print(pop.astype(int))
horizontalStart = HORIZONTAL
refresh(field, population)
flags = pygame.DOUBLEBUF | pygame.HWSURFACE# | pygame.FULLSCREEN
screen = pygame.display.set_mode((WIDTH , HEIGHT), flags)
clock = pygame.time.Clock()
running = True
numbersPG = [pygame.K_0, pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5, pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9]

def number(n):
    if n == pygame.K_0:
        return 0
    if n == pygame.K_1:
        return 1
    if n == pygame.K_2:
        return 2
    if n == pygame.K_3:
        return 3
    if n == pygame.K_4:
        return 4
    if n == pygame.K_5:
        return 5
    if n == pygame.K_6:
        return 6
    if n == pygame.K_7:
        return 7
    if n == pygame.K_8:
        return 8
    if n == pygame.K_9:
        return 9
menuCursor = 0
top_bar_height = 20
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
           pygame.quit()
           running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_SPACE:
                if not AUTOMATIC:
                    step(field, population)
            if event.key == pygame.K_LEFT:
                menuCursor = (menuCursor - 1) % 9
            if event.key == pygame.K_RIGHT:
                menuCursor = (menuCursor + 1) % 9
            if event.key == pygame.K_r:  
                refresh(field, population)  
            if event.key == pygame.K_d:  
                RANDOM = not RANDOM
                refresh(field, population)
            if event.key == pygame.K_a:  
                AUTOMATIC = not AUTOMATIC                
            if event.key == pygame.K_e:
                ENVIRONMENT = not ENVIRONMENT
                refresh(field, population)
            if event.key == pygame.K_c:
                CHANGE_ENVIRONMENT = not CHANGE_ENVIRONMENT
                refresh(field, population)
            if event.key == pygame.K_RETURN:  
                if menuCursor == 0:
                    RANDOM = not RANDOM
                    refresh(field, population)
                if menuCursor == 1:
                    AUTOMATIC = not AUTOMATIC
                if menuCursor == 2:
                    ENVIRONMENT = not ENVIRONMENT
                    refresh(field, population)
                if menuCursor == 3:
                    CHANGE_ENVIRONMENT = not CHANGE_ENVIRONMENT
                    refresh(field, population)
                if menuCursor == 8:
                    refresh(field, population)  
            for num in numbersPG:
                if event.key == num:
                    n = number(num)
                    if menuCursor == 4:
                        p = POPULATION_START * 10
                        POPULATION_START = p + n
                    if menuCursor == 5:
                        w = WATER_START * 10
                        WATER_START = w + n
                    if menuCursor == 6:
                        d = DESERT_START * 10
                        DESERT_START = d + n
                    if menuCursor == 7:
                        h = horizontalStart * 10
                        horizontalStart = h + n
            if event.key == pygame.K_BACKSPACE:  
                if menuCursor == 4:
                    POPULATION_START //= 10
                if menuCursor == 5:
                    WATER_START //= 10
                if menuCursor == 6:
                    DESERT_START //= 10
                if menuCursor == 7:
                    horizontalStart //= 10
        elif event.type == pygame.MOUSEBUTTONDOWN:
            p1, p2, p3 = pygame.mouse.get_pressed()
            if p1:
                x, y = pygame.mouse.get_pos()
                if y >= top_bar_height:
                    j = int(x // DIM_SQUARE)
                    i = int((y - top_bar_height) // DIM_SQUARE)
                    population[i][j] = 1 - population[i][j]
    if AUTOMATIC:
        step(field, population)
    screen.fill((0,0,0))
    textSeason = myfont.render('season: ' + str(numIter), True, (255, 255, 255))
    textPop = myfont.render('population: ' + str(int(sum(sum(population)))), True, (255, 255, 255))
    colors = []
    for i in range(9):
        if i == menuCursor:
            colors += [(0, 255, 255)]
        else:
            colors += [(255, 255, 255)]
    textRandom = myfont.render('ranDom: ' + str(RANDOM), True, colors[0])
    textAutom = myfont.render('Automatic: ' + str(AUTOMATIC), True, colors[1])
    textEnvir = myfont.render('Environment: ' + str(ENVIRONMENT), True, colors[2])
    textChange = myfont.render('Change environment: ' + str(CHANGE_ENVIRONMENT), True, colors[3])
    textPopStart = myfont.render('#people start: ' + str(POPULATION_START), True, colors[4])
    textWaterStart = myfont.render('#water start: ' + str(WATER_START), True, colors[5])
    textDesertStart = myfont.render('#desert start: ' + str(DESERT_START), True, colors[6])
    textHoriz = myfont.render('#cells in a row start: ' + str(horizontalStart), True, colors[7])
    textRestart = myfont.render('Restart?', True, colors[8])
    
    
    for i in range(VERTICAL):
        for j in range(HORIZONTAL):
            color = (255 - (field[i][j] / 5) * 255, 255 - (field[i][j] / 5) * 100, 0)
            bordColor = list(color)
            bordColor[0] = max(0, bordColor[0] - 40)
            bordColor = tuple(bordColor)
            #print(color)
            pygame.draw.rect(screen, color, (DIM_SQUARE * j, DIM_SQUARE * i + top_bar_height, DIM_SQUARE, DIM_SQUARE))
            pygame.draw.rect(screen, bordColor, (DIM_SQUARE * j, DIM_SQUARE * i + top_bar_height, DIM_SQUARE, DIM_SQUARE), 2)
            if population[i][j] != 0:
                pygame.draw.circle(screen, (255, 0, 0), (int(DIM_SQUARE * j + DIM_SQUARE / 2), int(top_bar_height + DIM_SQUARE / 2 + DIM_SQUARE * i)), DIM_SQUARE // 4)
    screen.blit(textSeason, (4, 1))
    screen.blit(textPop, (100, 1))

    menu_texts = [
        textRandom,
        textAutom,
        textEnvir,
        textChange,
        textPopStart,
        textWaterStart,
        textDesertStart,
        textHoriz,
        textRestart,
    ]
    padding = 12
    y = 1
    font_height = textSeason.get_height()
    x = textPop.get_rect(topleft=(100, 1)).right + padding
    for surf in menu_texts:
        if x + surf.get_width() > WIDTH - 4:
            y += font_height + 2
            x = 4
        screen.blit(surf, (x, y))
        x += surf.get_width() + padding
    top_bar_height = y + font_height + 2
    pygame.display.update()  # Or pygame.display.flip()
     
     