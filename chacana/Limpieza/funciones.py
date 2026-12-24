import os
from moviepy.editor import VideoFileClip
import cv2
import numpy as np
import shutil
from datetime import datetime
from functools import reduce

directorio_main = ["..", "..", ".local", "share", "ASIMeteorCap", "CapObj", "CapObj"]
directorio_listos = ["/media", "oduc", "TOSHIBA EXT", "CapObj", "Listos"]
directorio_rechazados = ["..", "..", ".local", "share", "ASIMeteorCap", "CapObj", "rechazados"]

carpeta_main = reduce(os.path.join, directorio_main)
carpeta_listos = reduce(os.path.join, directorio_listos)
carpeta_rechazados = reduce(os.path.join, directorio_rechazados)

#Esta funcion se encarga de retornar la duracion del video en segundos y el peso del video en MB
def metadata_video(path:str):
    video = VideoFileClip(path)
    duracion = video.duration
    peso = os.path.getsize(path) / (1024 * 1024)
    video.close()
    return duracion, peso

#Esta funcion se encarga de retornar el brillo promedio y la desviacion estandar del brillo de un video
def brillo_data(video_path:str):
    capture = cv2.VideoCapture(f'{video_path}')
    brillo = []
    while capture.isOpened():
        ret, frame = capture.read()
        if ret == True:
            brillo.append(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).mean())
            
            if cv2.waitKey(1) & 0xFF == ord('s'):
                break
        else:
            break
    capture.release()
    cv2.destroyAllWindows()
    return round(np.mean(brillo), 2), round(np.std(brillo), 2)

def mover_video(dia, video:str, aceptado:bool):
    if aceptado:
        try:
            # Intentar mover a disco externo (TOSHIBA EXT)
            print("Moviendo a TOSHIBA EXT")
            carpeta = os.path.join(carpeta_listos, dia)
            os.makedirs(carpeta, exist_ok=True)
            nuevo_path = os.path.join(carpeta, os.path.basename(video))
            shutil.move(video, nuevo_path)
        except Exception as e1:
            print(f"Error al mover a TOSHIBA EXT: {e1}")
            try:
                # Intentar mover localmente si falla el movimiento externo
                print("Moviendo a local")
                carpeta = os.path.join(carpeta_main, "Listos", dia)
                os.makedirs(carpeta, exist_ok=True)
                nuevo_path = os.path.join(carpeta, os.path.basename(video))
                shutil.move(video, nuevo_path)
            except Exception as e2:
                print(f"Error al mover a local: {e2}")
    else:
        print(f"Moviendo a rechazados")
        carpeta = os.path.join(carpeta_rechazados, dia)
        os.makedirs(carpeta, exist_ok=True)
        nuevo_path = os.path.join(carpeta, os.path.basename(video))
        os.rename(video, nuevo_path)
    print(" ")

def espacio_disco(path: str):
    total, used, free = shutil.disk_usage(path)
    total = total / (1024 ** 3)
    used = used / (1024 ** 3)
    ocupado = round((used / total) * 100, 2)
    return ocupado

def delete():
    #Borrar si la carpeta lleva dos dias
    hoy = datetime.today()    
    path = os.path.join(carpeta_rechazados)
    os.makedirs(path, exist_ok=True)
    for fecha in os.listdir(path):
        anho = int(fecha[:4])
        mes = int(fecha[5:7])
        dia = int(fecha[8:10])
        fecha_dt = datetime(anho, mes, dia)
        diferencia = int(str(hoy - fecha_dt)[:2])
        if diferencia >= 2:
            shutil.rmtree(os.path.join(path, fecha))


    #Borrar segun almacenamiento
    ocupado = espacio_disco("/")
    print(ocupado)
    while ocupado > 80:
        shutil.rmtree(carpeta_rechazados)
        ocupado = espacio_disco("/")

def delete_empty_folders():
    for carpeta, subcarpetas, archivos in os.walk(carpeta_main, topdown=False):
        if not subcarpetas and not archivos:  # Si no hay subcarpetas ni archivos
            os.rmdir(carpeta)

def limpieza():
    #Recorremos las carpetas, cada carpeta es un dia diferente
    if os.listdir(carpeta_main):
        for dia in os.listdir(carpeta_main):
            for video in os.listdir(os.path.join(carpeta_main, dia)):
                video_path = os.path.join(carpeta_main, dia, video)
                #Obtenemos la duracion y peso del video
                duracion, peso = metadata_video(video_path) 

                #Si dura mas de 20s o pesa mas de 1Gb, es rechazado
                if duracion > 20 or peso > 1000:
                    print(f"El video {video} es muy largo o pesado, se moverá a otra carpeta")
                    mover_video(os.path.basename(os.path.dirname(video_path)), video_path, False)
                else:

                    #Obtenemos el promedio y la desviacion estandar del brillo del video
                    brillo_avg, desv = brillo_data(video_path)

                    #Si el brillo es mayor a 8 o la desviacion es mayor a 0.3 es rechazado
                    if brillo_avg >= 8 or desv >= 0.29:
                        print(f"El video {video} es muy brillante o tiene mucha variación en el brillo, se moverá a otra carpeta")
                        mover_video(os.path.basename(os.path.dirname(video_path)), video_path, False)

                    #Si pasa las condiciones anteriores, es apto para su analisis
                    else:
                        print(f"El video {video} es apto para su análisis")
                        mover_video(os.path.basename(os.path.dirname(video_path)), video_path, True)

        #Borramos las carpetas que han quedado vacias
        delete_empty_folders()

    #Borramos los videos si llevan mas de dos dias
    delete()

# @ymotomy
