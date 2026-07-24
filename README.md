# maf-first-orchestration

## Ejecutar

1. Crear un entorno virtual si no existe:

```powershell
python -m venv .venv
```

2. Activar el entorno:

```powershell
.venv\Scripts\Activate.ps1
```

3. Instalar dependencias:

```powershell
pip install -r requirements.lock.txt
```

4. Crear el archivo `.env` a partir de `.env.example` y definir tu `GROQ_API_KEY`.

5. Levantar la interfaz de agentes:

```powershell
devui . --no-auth --reload
```

Abre `http://127.0.0.1:8080` en el navegador.

6. En la UI, selecciona la entidad `first_workflow`.

7. Escribe un prompt y ejecuta el workflow.

El workflow de ejemplo hace dos pasos:

- `planner`: analiza la solicitud y crea un plan
- `reviewer`: revisa el plan y devuelve una versión final

## Configuración de modelo

El proyecto usa Groq por defecto mediante la API compatible con OpenAI.

Variables de entorno:

- `MODEL_PROVIDER=groq`
- `GROQ_API_KEY=...`
- `GROQ_MODEL=llama-3.3-70b-versatile`
- `GROQ_BASE_URL=https://api.groq.com/openai/v1`

Opcionalmente todavía puedes usar:

- `MODEL_PROVIDER=ollama`
- `MODEL_PROVIDER=foundry`

## Cómo arrancar el primer workflow

El primer workflow está expuesto como la entidad `first_workflow`.

1. Ejecuta `devui . --no-auth --reload`
2. Abre `http://127.0.0.1:8080`
3. Selecciona `first_workflow`
4. Escribe una solicitud, por ejemplo: `Diseña una API para registrar tareas`
5. Pulsa ejecutar y revisa la salida de `planner` y `reviewer`

## Entrada Del Workflow

Este workflow acepta un único texto de entrada.

En la UI deberías ver un campo simple para escribir el prompt, no el formulario avanzado con `role`, `contents`, `author_name` y otros campos.

## Estructura Final

La idea del proyecto es que la raíz quede limpia y que cada prueba de workflow viva en su propia carpeta.

Estructura recomendada:

```text
maf-first-orchestration/
  README.md
  requirements.lock.txt
  .env
  .env.example
  app/
    model_provider.py
  first_workflow/
    __init__.py
    definition.py
```

Reglas prácticas:

- La raíz solo debe tener documentación, configuración y puntos de entrada mínimos.
- Cada workflow nuevo debe vivir en su propio paquete, por ejemplo `second_workflow/` o `research_workflow/`.
- `__init__.py` debe exportar `workflow`, no concentrar toda la lógica.
- La implementación real del flujo debe ir en un módulo separado como `definition.py`.
- `app/model_provider.py` debe quedarse como configuración compartida de clientes y modelos.
- Cada workflow que quieras probar con DevUI debe ser un paquete de primer nivel, porque DevUI escanea la raíz del proyecto.
- No mantengas una segunda copia del workflow dentro de `app/workflows/`.

Si agregas más pruebas de workflows, sigue este patrón:

1. Crea una carpeta nueva en la raíz, por ejemplo `second_workflow/`.
2. Expón `workflow` desde su `__init__.py`.
3. Mantén la lógica en un archivo aparte, normalmente `definition.py`.
4. Reutiliza `app/model_provider.py` para no duplicar la configuración del modelo.
