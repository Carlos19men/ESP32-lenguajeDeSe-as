/*
 * ESP32 - Receptor de Lengua de Senas
 * 
 * Recibe caracteres por serial desde Python y los muestra en pantalla OLED
 * 
 * Hardware:
 * - ESP32
 * - Pantalla OLED SSD1306 128x64 (I2C)
 *   - SDA -> GPIO 21
 *   - SCL -> GPIO 22
 * 
 * Librerias necesarias:
 * - Adafruit SSD1306
 * - Adafruit GFX Library
 */

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

// Configuracion OLED
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1  // Reset pin (o -1 si no se usa)
#define SCREEN_ADDRESS 0x3C  // Direccion I2C (0x3C o 0x3D)

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

// Variables
String textoRecibido = "";
String ultimaLetra = "";
unsigned long ultimoTiempo = 0;
const int TIMEOUT_CONEXION = 5000;  // 5 segundos sin datos = desconectado

void setup() {
  // Inicializar serial
  Serial.begin(115200);
  
  // Inicializar OLED
  if(!display.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS)) {
    Serial.println(F("Error: No se encontro pantalla OLED"));
    while(1);  // Detener si no hay pantalla
  }
  
  // Limpiar pantalla
  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  
  // Mensaje de inicio
  mostrarPantallaInicio();
  
  Serial.println("ESP32 listo para recibir datos");
}

void loop() {
  // Verificar si hay datos disponibles
  if (Serial.available() > 0) {
    // Leer caracter
    char c = Serial.read();
    
    // Ignorar caracteres de control excepto newline
    if (c == '\n' || c == '\r') {
      if (textoRecibido.length() > 0) {
        procesarLetra(textoRecibido);
        textoRecibido = "";
      }
    } else if (c >= 'A' && c <= 'Z') {
      textoRecibido += c;
    }
    
    ultimoTiempo = millis();
  }
  
  // Verificar timeout de conexion
  if (millis() - ultimoTiempo > TIMEOUT_CONEXION && ultimaLetra != "") {
    mostrarDesconectado();
    ultimaLetra = "";
  }
}

void procesarLetra(String letra) {
  ultimaLetra = letra;
  
  // Limpiar pantalla
  display.clearDisplay();
  
  // Titulo
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println("Lengua de Senas");
  display.drawLine(0, 10, SCREEN_WIDTH, 10, SSD1306_WHITE);
  
  // Letra grande en el centro
  display.setTextSize(4);
  int16_t x1, y1;
  uint16_t w, h;
  display.getTextBounds(letra, 0, 0, &x1, &y1, &w, &h);
  int x = (SCREEN_WIDTH - w) / 2;
  int y = (SCREEN_HEIGHT - h) / 2 + 5;
  display.setCursor(x, y);
  display.println(letra);
  
  // Indicador de conexion
  display.setTextSize(1);
  display.setCursor(SCREEN_WIDTH - 20, SCREEN_HEIGHT - 10);
  display.print("OK");
  
  // Actualizar pantalla
  display.display();
  
  // Enviar confirmacion
  Serial.print("Recibido: ");
  Serial.println(letra);
}

void mostrarPantallaInicio() {
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println("ESP32 - OLED");
  display.println("");
  display.println("Esperando");
  display.println("conexion...");
  display.println("");
  display.setTextSize(2);
  display.println("  Ready");
  display.display();
}

void mostrarDesconectado() {
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 20);
  display.println("  Desconectado");
  display.println("");
  display.println("  Esperando...");
  display.display();
}
