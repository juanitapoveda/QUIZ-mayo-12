import matplotlib.pyplot as plt # importamos la libreria para poder graficar

def polinomica(grado, coe, ini, fin):
    
    # Creamos la tabla de valores para graficar 
    x_v = [] # creamos una lista vacia para almacenar los valores de x
    y_v = [] # creamos una lista vacia para almacenar los valores de y
    
    # creamos un bucle while para empezar con los valores para graficar, usamos while para poder graficar decimales
    
    x = ini #empezamos a x desde el inicio que indica el usuario
    
    while x <= fin: # mientras x sea menor o igual all rango del usuario se hayan los valores
        
        c = 0 # aqui estara almacenado el resultado del polinomio indicado por el usuario.
        
        # Creamos nuestra funcion polinomica siguiendo la formula general:
        gradom = grado
        for i in coe:
            
            c = c + i * (x**gradom)
            
            # disminuimos el grado a medida que avanza el bucle, para completar la funcion polinomica:
            
            gradom = gradom - 1
            
        # guardamos los valores calculados en x y y en las litas calculadas anteriormente.
        y_v.append(c)
        x_v.append(x)

        x = x + 0.1 # se le suma a la x decimal por decimal
        
    #graficar la funcion
    
    plt.plot(x_v, y_v) # aqui llamamos a la biblioteca para primero graficar los valores almacenados en x y y
    plt.grid(True) # aqui usamos la biblioteca para crear una cuadricula
    plt.title('Grafica de funcion polinomica') # le ponemos titulo a la grafica
    plt.xlabel('x') # le ponemos una etiqueta al eje x
    plt.ylabel('y') # le ponemos una etiqueta al eje y
    
    plt.show()#mostramos la grafica

# ingreso de datos

grado = int(input('Ingrese el grado de la funcion: '))

coe = []

# iniciamos un bucle para ingresar los coeficientes dependiendo del grado de la funcion, el bucle sirve para lograr pedir cada uno de los coeficientes hasta rellenar el grado.

for i in range(grado + 1): # le sumamos uno al rango de la funcion para el numero que no tiene x.
   
   coeficiente = float(input('Ingrese uno por uno los coeficientes de la funcion: '))
   
   coe.append(coeficiente) # rellenamos la lista de coeficientes con los ingresados por el usuario
   
#pedimos el rango desde donde el usuario quiere que la funcion sea graficada

inicio = float(input('Ingresa el valor desde el que quieres empezar a graficar: '))
final = float(input('Ingresa el valor en donde quieres dejar de graficar: '))
   
#operar la funcion

polinomica(grado, coe, inicio, final)
    
        