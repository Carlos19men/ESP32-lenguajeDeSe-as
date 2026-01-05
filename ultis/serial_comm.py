import serial
import serial.tools.list_ports
import time
import threading

class SerialCommunicator:
    def __init__(self, baudrate=115200, timeout=1):
        """
        Inicializa el comunicador serial para ESP32
        
        Args:
            baudrate: Velocidad de comunicacion (debe coincidir con ESP32)
            timeout: Timeout para lectura serial
        """
        self.baudrate = baudrate
        self.timeout = timeout
        self.puerto = None
        self.serial_conn = None
        self.conectado = False
        self.ultimo_mensaje = ""
        self.tiempo_ultimo_envio = 0
        self.intervalo_minimo = 0.5  # Segundos entre envios
        
    def detectar_puerto_esp32(self):
        """
        Detecta automaticamente el puerto del ESP32
        
        Returns:
            str: Nombre del puerto o None si no se encuentra
        """
        puertos = serial.tools.list_ports.comports()
        
        # Buscar ESP32 por descripcion
        for puerto in puertos:
            descripcion = puerto.description.lower()
            # ESP32 suele aparecer como "USB Serial" o contiene "CP210" o "CH340"
            if any(keyword in descripcion for keyword in ['cp210', 'ch340', 'usb serial', 'esp32']):
                print(f"✅ ESP32 detectado en: {puerto.device}")
                print(f"   Descripcion: {puerto.description}")
                return puerto.device
        
        # Si no se detecta automaticamente, mostrar puertos disponibles
        if puertos:
            print("⚠️  No se detecto ESP32 automaticamente. Puertos disponibles:")
            for i, puerto in enumerate(puertos):
                print(f"   [{i}] {puerto.device} - {puerto.description}")
            return puertos[0].device  # Retornar el primero por defecto
        
        return None
    
    def conectar(self, puerto=None):
        """
        Conecta al ESP32 via serial
        
        Args:
            puerto: Puerto especifico o None para auto-deteccion
            
        Returns:
            bool: True si la conexion fue exitosa
        """
        if self.conectado:
            print("⚠️  Ya esta conectado")
            return True
        
        # Auto-detectar puerto si no se especifica
        if puerto is None:
            puerto = self.detectar_puerto_esp32()
        
        if puerto is None:
            print("❌ No se encontro ningun puerto serial")
            return False
        
        try:
            self.serial_conn = serial.Serial(
                port=puerto,
                baudrate=self.baudrate,
                timeout=self.timeout
            )
            time.sleep(2)  # Esperar a que el ESP32 se reinicie
            self.conectado = True
            self.puerto = puerto
            print(f"✅ Conectado a {puerto} @ {self.baudrate} baud")
            return True
            
        except serial.SerialException as e:
            print(f"❌ Error al conectar: {e}")
            return False
    
    def desconectar(self):
        """Cierra la conexion serial"""
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.close()
            self.conectado = False
            print("✅ Desconectado del puerto serial")
    
    def enviar_caracter(self, caracter):
        """
        Envia un caracter al ESP32
        
        Args:
            caracter: Caracter a enviar
            
        Returns:
            bool: True si se envio exitosamente
        """
        if not self.conectado or not self.serial_conn:
            print("⚠️  No hay conexion serial")
            return False
        
        # Control de frecuencia de envio
        tiempo_actual = time.time()
        if tiempo_actual - self.tiempo_ultimo_envio < self.intervalo_minimo:
            return False  # Evitar saturar el ESP32
        
        # Evitar enviar el mismo mensaje repetidamente
        if caracter == self.ultimo_mensaje:
            return False
        
        try:
            # Enviar caracter
            mensaje = f"{caracter}\n"
            self.serial_conn.write(mensaje.encode('utf-8'))
            self.serial_conn.flush()
            
            self.ultimo_mensaje = caracter
            self.tiempo_ultimo_envio = tiempo_actual
            
            print(f"📤 Enviado: '{caracter}'")
            return True
            
        except serial.SerialException as e:
            print(f"❌ Error al enviar: {e}")
            self.conectado = False
            return False
    
    def leer_respuesta(self):
        """
        Lee respuesta del ESP32 (si hay)
        
        Returns:
            str: Mensaje recibido o None
        """
        if not self.conectado or not self.serial_conn:
            return None
        
        try:
            if self.serial_conn.in_waiting > 0:
                mensaje = self.serial_conn.readline().decode('utf-8').strip()
                return mensaje
        except Exception as e:
            print(f"⚠️  Error al leer: {e}")
        
        return None
    
    def esta_conectado(self):
        """Verifica si la conexion esta activa"""
        return self.conectado and self.serial_conn and self.serial_conn.is_open
