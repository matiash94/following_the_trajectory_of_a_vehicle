import serial, time
#https://pypi.org/project/pyserial/

from matplotlib import pyplot  as plt#https://matplotlib.org/tutorials/introductory/pyplot.html
#https://pypi.org/project/matplotlib/

import cv2#open cv library
#https://pypi.org/project/opencv-python/


#CREACION DE GRAFICOS 2D Y 3D
#si quiero crear dos graficos por separado (en ventanas diferentes)
fig = plt.figure()#objeto 1 (o instancia 1)
fig1 = plt.figure()#objeto 2 (o instancia 2)
ax1=fig.add_subplot(111,projection='3d')
ax2 = fig1.add_subplot(1,1,1)
# en las funciones debo usar 
#ax1.plot(xs,ys,zs)#grafico 3d
#ax2.plot(xs,ys)#grafico 2d


'''
#si quiero crear dos graficos en una misma ventana ------------------
fig = plt.figure() #creo 1 solo objeto
ax1=fig.add_subplot(121,projection='3d')#los dos primeros num se refieren a la cant de graficos vertical y horizontalmente.. el 3er numero es la ID del grafico
ax2=fig.add_subplot(1,2,2)
#en las funciones debo usar:
ax1.plot(xs,ys,zs)#grafico 3d
ax2.plot(xs,ys)#grafico 2d
'''

#read the image -- cv2.imread() carga en memoria un array con los pixeles de la imagen
img=cv2.imread('la_plata.PNG',1)#1 equivale a llamar a la funcion IMREAD_COLOR --> If set, always convert image to the 3 channel BGR color image.
#print(type(img))
#print(img)
img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)#
#https://opencv-python-tutroals.readthedocs.io/en/latest/py_tutorials/py_gui/py_image_display/py_image_display.html
#dimensions = img.shape
#print(dimensions)#da un arreglo de 3 componentes, la 1era es la dimension en y, y la 2da componente es la dimension en xrange
#print(type(dimensions))#tuple
#print(dimensions[0])
#print(type(dimensions[0]))#class "int"

arduino = serial.Serial('COM3', 9600,timeout=2)# configura conexion serial con arduino
#https://pythonhosted.org/pyserial/shortintro.html

time.sleep(2)#espera dos segundos

archivo = open('hcc_read.txt','a')#archivo donde se guardan las coordenadas que envia arduino

xs=[]
ys=[]
zs=[]

while True:
	try:
		if arduino.inWaiting()>0:#inwaiting get the numbers of bytes in the receiver buffer (type: int)
		
			#LECTURA DE DATOS RECIBIDOS DE ARDUINO----------------------------------------------------
			rawString = arduino.readline()#lee el buffer hasta salto de linea (return type: byte)
			#print(type((rawString)))
			#print(rawString)
			
			#a continuacion hay que convertir rawString a String
			rx=rawString.decode('utf-8')#otra forma seria rx=str(rawString) -- pero al imprimir en pantalla sigue mostrando b'texto'
			print(rx)
			#print(type(rx))
			
			rx1 = rx.split(',')#por algun motivo el tercer elemento de rx1 incluye los simbolos \r\n. rx1 is type list
			print(rx1)
			
			rx2=rx1[2].split('\r\n')#al tercer elemento de rx1, lo divido en una lista de dos elementos. El 1er elemento tiene al numero
			#print(rx2[0])
			#print(type(rx2[0]))
			rx1[2]=rx2[0]#al tercer elemento de rx1 (con el simbolo \r\n), lo reemplazo por el elemento sin el simbolo \r\n
			print(rx1)
			#print(type(rx1))#type list
			
			xs.append(float(rx1[0]))
			ys.append(float(rx1[1]))
			zs.append(float(rx1[2]))
			#FIN DE LECTURA DE DATOS RECIBIDOS POR ARDUINO----------------------------------------------------
			
			#GENERACION DE TRAYECTORIA 3D
			ax1.clear()#sin el clear, superpone graficos nuevos a los anteriores.. por ejemplo, empieza a agregar "label" a medida que se leen coordenadas
			ax1.plot(xs,ys,zs,label='trayectoria')
			ax1.legend()#muestra el "label"
			ax1.set_title('grafico 3D')
			
			
			#fig.clear()#no modifica nada - estaba probando
			#plt.close()#cierra la ventana anterior, pero la abre en otro lado
			#ax1.plot(xs,ys,zs)#probando grafico 3d en subplot.. hace un grafico en 2d con dos curvas!!!
			
			#GENERACION DE MAPA 2D
			ax2.clear()
			ax2.imshow(img)
			ax2.scatter(xs,ys,label='2d path')
			ax2.legend()
			ax2.set_title('grafico 2d')
			
			
			#comandos usados mientras se probaba y hacia el programa (no estan asociados a una instancia)
			#plt.scatter(xs,ys)
			#plt.plot(xs,ys)
			#plt.draw()#lo puse para probar.. pero no hace nada.. en el ejemplo "rotating 3d plot" se lo usa
			
			
			
			#GUARDADO DE LAS COORDENADAS ENVIADAS POR ARDUINO
			archivo.write(rx)
			#archivo.write('\n')#al final gracias al comando rawString.decode('utf-8') no es necesario agregar '\n'
			
			#ENVIO DE DATOS A ARDUINO
			data = open('coord.txt','r')
			x = data.readline()
			data.close()
			if x != '':
				print(f'se ingresaron las coordenadas {x}')
				arduino.write(x.encode())#se envia a arduino en datatype "bytes"
				print('-----------------------------------------------------------------')
				data = open('coord.txt','w')
				data.write('')
				data.close()
			#FIN DE ENVIO DE DATOS A ARDUINO
			
			plt.pause(0.1)
			
	except KeyboardInterrupt:
		print('\n...Program Stopped Manually!')
		archivo.close()
		break