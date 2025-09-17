import pygame
import sys
import random

pygame.init()
ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pelotita rebotando con bloques")

# Colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
ROJO = (255, 0, 0)
AZUL = (0, 0, 255)
VERDE = (0, 255, 0)
AMARILLO = (255, 255, 0)

# Sistema de puntaje
puntaje = 0
fuente = pygame.font.Font(None, 36)

# Propiedades de la pelota
radio = 15
x = ANCHO // 2
y = ALTO // 2
vel_x = 5
vel_y = 5

# Propiedades de la paleta
paleta_ancho = 100
paleta_alto = 15
paleta_x = (ANCHO - paleta_ancho) // 2
paleta_y = ALTO - paleta_alto - 10
paleta_vel = 7

# Ultima actualizacion: Estado del juego para la pausa
juego_iniciado = False  # Ultima actualizacion: Variable para controlar si el juego ha comenzado
tiempo_inicio = pygame.time.get_ticks()  # Ultima actualizacion: Tiempo en milisegundos al inicio del juego
tiempo_espera = 3000  # Ultima actualizacion: 3 segundos de espera

# Propiedades de los bloques
bloque_ancho = 75
bloque_alto = 25
bloques = []

# Ultima actualizacion: Función para crear bloques con espacios aleatorios
def crear_bloques_aleatorios():
    colores_bloques = [AZUL, VERDE, AMARILLO]
    num_filas = 8  # Ultima actualizacion: Abarcamos más filas
    num_columnas = int(ANCHO / bloque_ancho)
    probabilidad_bloque = 0.7  # Ultima actualizacion: Probabilidad de que se genere un bloque

    for fila in range(num_filas):
        for columna in range(num_columnas):
            if random.random() < probabilidad_bloque:  # Ultima actualizacion: Generar bloques al azar
                color = random.choice(colores_bloques)
                # Ultima actualizacion: Los bloques pueden ocupar más de la mitad superior
                bloque_rect = pygame.Rect(columna * bloque_ancho + 5, fila * bloque_alto + 50, bloque_ancho - 10, bloque_alto - 5)
                bloques.append((bloque_rect, color))

crear_bloques_aleatorios() # Ultima actualizacion: Llamamos a la nueva función

reloj = pygame.time.Clock()

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Ultima actualizacion: Control de la pausa inicial
    if not juego_iniciado:
        tiempo_actual = pygame.time.get_ticks()
        if tiempo_actual - tiempo_inicio >= tiempo_espera:
            juego_iniciado = True
        else:
            # Ultima actualizacion: Mientras está en pausa, solo dibujar y no mover la pelota
            pantalla.fill(NEGRO)
            # Ultima actualizacion: Mostrar mensaje de espera
            texto_espera = fuente.render("¡Prepárate!", True, BLANCO)
            texto_rect = texto_espera.get_rect(center=(ANCHO // 2, ALTO // 2))
            pantalla.blit(texto_espera, texto_rect)
            pygame.display.flip()
            reloj.tick(60)
            continue # Ultima actualizacion: Volver al inicio del bucle sin ejecutar el resto del código

    # Control del movimiento de la paleta
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and paleta_x > 0:
        paleta_x -= paleta_vel
    if teclas[pygame.K_RIGHT] and paleta_x < ANCHO - paleta_ancho:
        paleta_x += paleta_vel

    # Mover la pelota
    x += vel_x
    y += vel_y

    # Rebotar en los bordes
    if x - radio <= 0 or x + radio >= ANCHO:
        vel_x = -vel_x
    if y - radio <= 0:
        vel_y = -vel_y

    # Colisión de la pelota con la paleta
    paleta_rect = pygame.Rect(paleta_x, paleta_y, paleta_ancho, paleta_alto)
    if y + radio >= paleta_y and x + radio >= paleta_x and x - radio <= paleta_x + paleta_ancho:
        if vel_y > 0:
            vel_y = -vel_y
            vel_x *= 1.05
            vel_y *= 1.05

    # Detección de colisión con los bloques
    bloques_a_eliminar = []
    pelota_rect = pygame.Rect(x - radio, y - radio, radio * 2, radio * 2)
    for bloque, color in bloques:
        if pelota_rect.colliderect(bloque):
            vel_y = -vel_y
            bloques_a_eliminar.append((bloque, color))
            puntaje += 100
            break

    # Eliminar los bloques que colisionaron
    for bloque_eliminar in bloques_a_eliminar:
        bloques.remove(bloque_eliminar)

    # Fin del juego si la pelota toca el borde inferior
    if y + radio > ALTO:
        print("¡Fin del juego! Tu puntaje fue:", puntaje)
        pygame.quit()
        sys.exit()

    # Dibujar todo
    pantalla.fill(NEGRO)
    pygame.draw.circle(pantalla, ROJO, (int(x), int(y)), radio)
    pygame.draw.rect(pantalla, BLANCO, paleta_rect)
    for bloque, color in bloques:
        pygame.draw.rect(pantalla, color, bloque)

    texto_puntaje = fuente.render(f"Puntaje: {puntaje}", True, BLANCO)
    pantalla.blit(texto_puntaje, (10, 10))
    
    pygame.display.flip()
    reloj.tick(60)

