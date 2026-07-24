# AGENTS.md

## Propósito

Este repositorio contiene pruebas independientes de workflows agénticos usando Microsoft Agent Framework y DevUI. El proveedor principal actual es Groq.

## Estructura

```text
maf-first-orchestration/
├── app/
│   └── model_provider.py
├── first_workflow/
│   ├── __init__.py
│   └── definition.py
├── README.md
├── AGENTS.md
└── requirements.lock.txt
```

- `app/model_provider.py` contiene la configuración compartida de clientes y modelos.
- Cada workflow descubrible por DevUI debe vivir en un paquete de primer nivel: `first_workflow/`, `second_workflow/`, etc.
- Cada paquete debe exportar una variable llamada `workflow` desde `__init__.py`.
- La implementación debe estar en `definition.py` u otro módulo separado; no concentrar toda la lógica en `__init__.py`.
- No crear copias de workflows dentro de `app/workflows/`. DevUI escanea la raíz del proyecto.

## Configuración

- Copiar `.env.example` a `.env` y configurar `GROQ_API_KEY`.
- Nunca confirmar `.env`, API keys, tokens ni credenciales.
- Mantener `.env.example` sin secretos reales.
- El proveedor por defecto es `groq` y el modelo se configura con `GROQ_MODEL`.
- Groq debe utilizar el cliente de Chat Completions configurado en `app/model_provider.py`; no cambiarlo a Responses API sin validar compatibilidad.

## Ejecución

Desde la raíz del repositorio, con el entorno virtual activado:

```powershell
devui . --no-auth --reload
```

Abrir `http://127.0.0.1:8080`, seleccionar `first_workflow`, introducir un texto simple y ejecutar.

## Validación mínima

Antes de entregar cambios:

```powershell
python -m py_compile app\model_provider.py first_workflow\__init__.py first_workflow\definition.py
```

Si se modifica el contrato de entrada o salida, probar también el workflow desde DevUI. Mantener las salidas de los agentes breves para controlar el consumo de tokens.

## Convenciones de código

- Usar Python compatible con la versión del entorno virtual del proyecto.
- Mantener instrucciones de agentes claras, en español y con límites de longitud cuando el experimento no requiera respuestas extensas.
- Reutilizar `create_chat_client()` en lugar de crear clientes de modelo duplicados.
- Preferir tipos simples para entradas de DevUI, como `str`, cuando no se necesite un esquema complejo.
- Usar `apply_patch` para ediciones manuales.
- No ejecutar comandos destructivos ni revertir cambios existentes sin autorización explícita.

## Organización de nuevos workflows

Para agregar un experimento nuevo:

1. Crear una carpeta de primer nivel, por ejemplo `second_workflow/`.
2. Crear `second_workflow/__init__.py` que exporte `workflow`.
3. Implementar el flujo en `second_workflow/definition.py`.
4. Reutilizar `app.model_provider.create_chat_client`.
5. Actualizar el README si cambia la forma de ejecución o entrada.
6. Ejecutar la validación mínima y probarlo en DevUI.
