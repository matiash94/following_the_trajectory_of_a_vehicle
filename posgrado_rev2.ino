// se declaran variables globales
float x1,xf,y;
int Dx;
long ang1;
float z;


void setup() {
  Serial.begin(9600);

  //se inicializan los valores que son usados posteriormente
  xf = 200;
  x1 = 0;
  y=0;
  ang1 = 45;
  Dx = 5;
  z=0;
  
  delay(1000);
}


void loop() {

  if (Serial.available() > 0) {
  
    String inputstring1 = "";//se declaran variables que almacenaran lecturas del buffer.. son locales porque se necesiten solo una vez, al leerlas.
    String inputstring2 = "";
    boolean logical = false;

    while (Serial.available()>0) {
     
      char c = Serial.read();
      if( (c != ',') && (logical ==false) ) {
        inputstring1 += c;
      }

      if ( c== ','){
        logical = true;
      }

      if ((c != ',') && (logical ==true) ) {
        inputstring2 += c;
      }     
     }//termina el while
    //Serial.println(inputstring1 + ',' + inputstring2);//se usa para verificar lecturas

    //se convierte a entero los strings leidos
    long dist1 = inputstring1.toInt();//es variable local ya que solo se usa una vez, para calcular xf
    ang1 = inputstring2.toInt();//es global ya que se usa en cada loop del void loop
    
    xf=x1+dist1*cos(ang1*3.1415/180);//es global, ya que se usa en cada loop para ver si se llego al punto final
    //Serial.println(String(xf));

    if (cos(ang1*3.1415/180) > 0){//si cos(angulo) es positivo, DX debe ser positivo, para avanzar en x positivo
      Dx = 5;
    }
    else {
       Dx = -5;
    }

  }//termina el if(Serial.available()>0)---------------------------------------------------------------




//continua el void loop()
if (abs(xf-x1) < 10) {//Se evalua si se llego al punto final
  Dx = 0;
}

//coordenadas a enviar a Python
x1 = x1 + Dx;
y = y + tan(ang1*3.1415/180)*Dx;
z+=2;

Serial.println(String(x1) +','+ String(y) +','+ String(z));

delay(500);
}//termina void loop-------------------------------
