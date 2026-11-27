# Áridos Pro

Empecé este prototipo pensando en las empresas de áridos de Chile que todavía anotan sus despachos y consumos a mano. Quería explorar cómo una jefatura de planta podría gestionar materiales, camiones y despachos en un solo lugar, y detectar cuándo un camión gasta más combustible de lo esperado.

Desarrollé el prototipo entre febrero y marzo de 2026. Las capturas muestran la maqueta con datos ficticios, preparada para su primera publicación el **27 de noviembre de 2026**.

![Maqueta del panel de Áridos Pro con los despachos, el stock de materiales y una alerta de combustible del camión DEMO-01](media/panel-operativo.png)

## Ejemplo de un despacho

El camión **DEMO-01** tiene un rendimiento esperado de **3 km/L** y una tolerancia de **5 %**. En un despacho de **120 km**, el consumo estimado es de **40 L**. Si el operador registra **47,2 L**, el rendimiento del viaje resulta en **2,54 km/L** y el consumo supera lo previsto en **18 %**. La API guarda el consumo estimado y marca el despacho con `fuel_alert: true`. El panel ilustra cómo se podría mostrar ese resultado.

![Flujo de cálculo de combustible, desde configurar el rendimiento del camión hasta marcar un despacho fuera de tolerancia](media/flujo-combustible.png)

La regla compara la diferencia absoluta entre los litros registrados y los estimados con la tolerancia del camión. Cuando hay dos pesajes, el backend también calcula la carga neta. [Lógica de registro de un despacho](backend/app/api/operations.py)

## Hasta dónde llegó

- **API local.** FastAPI permite crear y listar camiones, clientes, productos y despachos. SQLAlchemy y Alembic definen el esquema en PostgreSQL, que también contempla choferes, faenas, pedidos y tiempos del ciclo de despacho.
- **Interfaz.** La presentación y el panel se hicieron en HTML, Tailwind CSS y Chart.js. El panel muestra cómo se verían el stock, los despachos del turno y los avisos de combustible con registros de ejemplo.
- **Pendientes.** Conectar el panel con la API, completar la gestión de choferes, faenas e inventario, e implementar el inicio de sesión y la separación de datos entre empresas.

## Probar en local

Para ver las pantallas, abre `frontend/index.html` en el navegador y selecciona **Ver prototipo**. Las hojas de estilo, fuentes y gráficos se cargan desde sus CDN.

Para levantar la API, usa **Python 3.12** y **Docker Compose**. Ejecuta estos comandos en PowerShell desde la raíz del repositorio.

```powershell
docker compose -f infra/docker-compose.yml up -d --wait db
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
Copy-Item backend/.env.example backend/.env
.\.venv\Scripts\python.exe -m alembic -c backend/alembic.ini upgrade head
.\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000
```

Abre `http://127.0.0.1:8000/docs` para probar los endpoints. La API se ejecuta en local con una base de desarrollo en el puerto `55432`. El backend usa PostgreSQL. Redis y MinIO están en Compose como integraciones previstas.

Para reproducir el ejemplo en Swagger, crea el camión con `POST /api/trucks` y un material con `POST /api/products`. El modelo de chofer existe en PostgreSQL. Para obtener su ID en la base de desarrollo, usa esta inserción de ejemplo.

```powershell
docker compose -f infra/docker-compose.yml exec -T db psql -U postgres -d saas_aridos -qAt -c "INSERT INTO drivers (id, rut, name, is_active, row_version) VALUES (gen_random_uuid(), 'DEMO-001', 'Chofer de ejemplo', true, 1) RETURNING id;"
```

Envía los tres IDs en `POST /api/dispatches` junto con `distance_km: 120` y `real_fuel_consumption: 47.2`. La respuesta devuelve `estimated_fuel_consumption: 40` y `fuel_alert: true`.
