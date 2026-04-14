# FoodPlease CRUD 🍕

FoodPlease es una aplicación web backend desarrollada con Django, estructurada en 3 capas (Modelo, Vista, Controlador/Template), encargada de la gestión del inventario y menú de un restaurante o servicio de delivery.

## Características

- 🏗️ **Arquitectura de 3 capas** aplicadas con el framework web Django.
- 📋 **CRUD Funcional** a través del Panel de Administración.
- 👀 **Vistas Basadas en Clases (CBV's):** Emplea `ListView` para renderizar el menú completo y `DetailView` para acceder dinámicamente a la ficha de cada plato.
- 🌐 Interfaz conectada al BackEnd mediante sistema de _templates_ heredables HTML pre-construido.

---

## 🚀 Guía de Instalación y Ejecución Local

Para clonar y correr el proyecto en sus propias máquinas locales, tus compañeros deben seguir los siguientes pasos:

### 1. Clonar el repositorio
Abre tu terminal y ejecuta el siguiente comando:
```bash
git clone <URL_DEL_REPOSITORIO>
cd <nombre-de-la-carpeta>
```

### 2. Crear un entorno virtual
Se recomienda utilizar un entorno virtual para aislar las dependencias del proyecto.
- **Mac / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```
- **Windows:**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```

### 3. Instalar las dependencias
Instala los módulos necesarios definidos en el archivo `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Configurar la Base de Datos Local
Debido a buenas prácticas, la base de datos SQL no se sube a Github. Por lo tu primera vez, debes generarla aplicando las migraciones:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Configuración para el CRUD (Crear Súperusuario)
Para tener gestión sobre los platos (Crear, Leer, Actualizar, Borrar), necesitas un usuario administrador temporal en tu sistema local:
```bash
python manage.py createsuperuser
```
> Sigue las instrucciones de la terminal e ingresa un nombre de usuario, correo y contraseña. *(La contraseña no se mostrará mientras escribes).*

### 6. Ejecutar el Servidor
Finalmente, arranca la aplicación:
```bash
python manage.py runserver
```

---

## 🛠️ Cómo Utilizar y Probar el CRUD

Una vez iniciado el servidor, hay dos urls importantes:

### 1. Panel de Administración `/admin/`
Ve a la ruta local `http://127.0.0.1:8000/admin/`.  
Ingresa con el superusuario que originaste en el **paso 5**. Podrás realizar todo lo siguiente:

- 🟢 **Crear ('C'):** Dar click al modelo **Productos** -> **Añadir**. Completa el nombre, precio, descripción e indica si está en disponibilidad. Manda a guardar.
- 🔵 **Leer ('R'):** La lista misma te leerá de la base de datos lo que ha sido grabado con anterioridad.
- 🟡 **Actualizar ('U'):** Puedes entrar de nuevo al artículo para editar una falta ortográfica de la descripción, o desde la lista inicial editar directamente la disponibilidad (check verde) y su precio, para luego darle a "Guardar".
- 🔴 **Borrar ('D'):** Seleccionando la casilla al lado izquierdo del producto en la tabla, el desplegable te dará la opción para borrar un ítem permanentemente.

### 2. Panel Público (Menú) `/menu/`
Ve a la ruta base de lectura `http://127.0.0.1:8000/menu/`.  
Aquí verás presentados de forma amena los resultados provenientes de la base de datos:
- Menú General.
- Interfaz de "Detalle" tras cliquear en algún plato.
