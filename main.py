import os
import random as rand
import time
import keyboard

grillaTam = 17          #Tamaño de el "mapa"
velocidad = 0.5         #Velocidad de la serpiente
manzanasCant = 4        #Manzanas generadas
tamSerp = 5             #Tamaño inicial de la serpiente

#Genera el borde
bordes = [(0,x) for x in range(grillaTam)] + [(x,0) for x in range(grillaTam)] + [(grillaTam,x) for x in range(grillaTam)] + [(x,grillaTam) for x in range(grillaTam)]
tecla_presionada = 's'              #Tecla presionada comienza para abajo
teclasValidas = ['w','a','s','d','up','left','right','down']   #Teclas validas que puede tomar el juego

sprites = ["#","+","S","H","·"]
#el orden de estos es: borde,manzana,cuerpo,cabeza,espacio
esASCII = False

if((input("¿Quieres personalizado? \nY/N  ")).upper() == "Y"):
    grillaTam = int(input("¿Que tamaño de grilla quieres?\nTamaño: "))
    velocidad = float(input("¿Que velocidad quieres?\nVelocidad: "))
    manzanasCant = int(input("¿Que cantidad de manzanas quieres?\nManzanas: "))
    tamSerp = int(input("¿Que tamaño inicial de serpiente quieres?\nTamaño: "))
    esASCII = input("¿Quieres ASCII?\nY/N  ").upper()=="Y"




def main():
    if (tamSerp >= (grillaTam // 2)-1):
        print("¡Tamaño de la serpiente mayor que el mapa!")
        return
    if (manzanasCant >= (grillaTam * grillaTam)-5):
        print("¡Demasiadas manzanas!")
        return
    if (manzanasCant <= 0):
        print("¡No hay manzanas!")
        return
    if (velocidad <= 0):
        print("Velocidad erronea")
        return
    serpiente = serpStart()
    manzanas = generarManzana(serpiente)
    serMan = [serpiente,manzanas]
    while(manzanas != -1):
        
        if(len(manzanas) == 0):
            manzanas = generarManzana(serpiente)
        if(mapa(serpiente,manzanas)):
            break
        serMan = logicaSerp(serpiente,manzanas)
        manzanas = serMan[1]
        serpiente = serMan[0]
        mapa(serpiente,manzanas)
        time.sleep(velocidad)
    print(f"\n\nFin del juego\nManzanas comidas: {len(serpiente)-tamSerp-1}\n\n\n")
    return None


def mapa(posSerp,posManzana):                   #Genera el mapa en base a las posiciones de la serpiente
    if (set(posSerp) & set(bordes)):            #Verifica si choco con la pared
        return True
    if (len(posSerp) != len(set(posSerp))):     #Verifica si la serpiente choca con sigo misma
        return True
    #Esto limpia la terminal
    if os.name == 'nt':  # Windows
        os.system('cls')
    else:  # Linux, macOS, Unix
        os.system('clear')
    print("\n\n\n")
    for x in range(grillaTam+1):
        fila = "                                               "
        if(not esASCII):
            for y in range(grillaTam+1):
                if((x,y) in bordes):
                    fila += "\033[38;2;0;0;0m█\033[0m"
                elif((x,y) in posSerp):                         #Para saber cual es la cabeza (°7°) :D
                    if((x,y) == posSerp[-1]):
                        fila += "\033[38;2;0;200;0m█\033[0m"
                    elif((x,y) == posSerp[-2]):
                        fila += "\033[38;2;0;230;0m█\033[0m"
                    else:
                        fila += "\033[38;2;0;255;0m█\033[0m"
                elif((x,y) in posManzana):
                    fila += "\033[38;2;255;0;0m█\033[0m"
                else:
                    fila += "█"
        else:
            for y in range(grillaTam+1):
                if((x,y) in bordes):
                    fila += sprites[0]
                elif((x,y) in posSerp):                         #Para saber cual es la cabeza (°7°) :D
                    if((x,y) == posSerp[-1]):
                        fila += sprites[3]
                    else:
                        fila += sprites[2]
                elif((x,y) in posManzana):
                    fila += sprites[1]
                else:
                    fila += sprites[-1]
        if(not esASCII):
            print(fila)
        else:
            print(fila+sprites[0])
    if(esASCII):
        print(("                                               "+(sprites[0] * grillaTam)))
    print("\n\n")
    return False

def generarManzana(posSerp):    #Devuelve una lista con las posiciones de las manzanas
    manzanas = []
    flag = manzanasCant
    while(flag > 0):
        newManzana = ((rand.randint(1,grillaTam-1)),(rand.randint(1,grillaTam-1)))
        if not (newManzana in manzanas) and not (newManzana in posSerp):
            manzanas.append(newManzana)
            flag -=1
    return manzanas

def serpStart():
    flag = tamSerp
    start = 1
    body = [(start,(grillaTam // 2))]
    while (flag > 0):
        start +=1
        body.append((start,(grillaTam // 2)) )
        flag -=1
    return body

def logicaSerp (posSerpiente,manzana):
    print(tecla_presionada)
    keyboard.on_press(guardarTecla)
    x = posSerpiente[-1][0]
    y = posSerpiente[-1][1]
    # Mover la cabeza
    if tecla_presionada == 's' or tecla_presionada == 'down':
        x += 1
    elif tecla_presionada == 'w' or tecla_presionada == 'up':
        x -= 1
    elif tecla_presionada == 'd' or tecla_presionada == 'right':
        y += 1
    elif tecla_presionada == 'a' or tecla_presionada == 'left':
        y -= 1
    posSerpiente.append((x,y))

    for x in range(len(manzana)):           #Si esta la manzana la elimina
        if (manzana[x] in posSerpiente):
            del(manzana[x])
            [posSerpiente,manzana]
            return [posSerpiente,manzana]
    
    del posSerpiente[0]
    return [posSerpiente,manzana]

def guardarTecla(event):    #Guarda la tecla
    global tecla_presionada
    if(event.name in teclasValidas):    #Verifica las teclas
        tecla_presionada = event.name

if __name__ == "__main__":
    main()