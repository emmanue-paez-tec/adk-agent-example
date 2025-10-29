# 🚀 Quickstart Guide - Retail Agent

Esta guía te ayudará a poner en marcha el agente de retail en menos de 5 minutos.

## Paso 1: Instalar Dependencias (1 min)

```bash
# Crear entorno virtual
python -m venv .venv

# Activar (Windows)
.venv\Scripts\activate

# Activar (macOS/Linux)
source .venv/bin/activate

# Instalar paquetes
pip install google-adk requests python-dotenv
```

## Paso 2: Configurar API Key (2 min)

1. Ve a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Crea una API Key
3. Crea un archivo `.env` desde la plantilla:

```bash
# En Windows
copy .env.example .env

# En macOS/Linux
cp .env.example .env
```

4. Edita `.env` y reemplaza la API key de ejemplo con la tuya:

```
GOOGLE_API_KEY=tu_api_key_aqui
```

**Nota**: El Google ADK lee automáticamente la API key desde el archivo `.env`. No necesitas configurarla en el código.

## Paso 3: Ejecutar el Agente (1 min)

```bash
python run.py
```

**Nota**: Si tienes `adk` instalado globalmente, también puedes usar:
```bash
adk run
```

## ¡Listo! Prueba estas conversaciones:

### Conversación 1: Búsqueda Simple
```
Tú: Hola
Agente: [Saludo y opciones]
Tú: Busco un teléfono
Agente: [Muestra productos]
Tú: Agrega el primero al carrito
Agente: [Confirma y muestra carrito]
```

### Conversación 2: Checkout Completo
```
Tú: Proceder al pago
Agente: [Solicita número de tarjeta]
Tú: 4532123456789012
Agente: [Solicita fecha]
Tú: 12/26
Agente: [Solicita CVV]
Tú: 123
Agente: [Confirma información]
Tú: Sí
Agente: [Solicita dirección]
Tú: Calle 123, Ciudad
Agente: [Solicita código postal]
Tú: 12345
Agente: [Confirma y procesa orden]
```

## Comandos Útiles

### Ejecutar en modo CLI
```bash
python run.py
```

O si tienes adk instalado:
```bash
adk run
```

### Ejecutar con interfaz web (si adk está instalado)
```bash
adk web --port 8000
```

## Solución Rápida de Problemas

### Error: "No .env file found"
```bash
# En Windows
copy .env.example .env

# En macOS/Linux
cp .env.example .env
```
Luego edita el archivo y agrega tu API key.

### Error: "Extra inputs are not permitted" con api_key
El Google ADK lee automáticamente la API key desde `.env`. No agregues `api_key` como parámetro en el código.

### No encuentra google-adk
```bash
pip install --upgrade google-adk
```

### Error de API Key
Verifica que tu archivo `.env` existe y tiene el formato correcto (sin espacios alrededor del `=`):
```
GOOGLE_API_KEY=AIza...
```

### El agente no responde
1. Verifica tu conexión a internet
2. Comprueba que tu API key es válida en [Google AI Studio](https://makersuite.google.com/app/apikey)
3. Intenta con otro modelo: edita `agent.py` y cambia `gemini-2.5-flash` por `gemini-1.5-flash`

## Próximos Pasos

- Lee el [README.md](README.md) para documentación completa
- Explora el código en [agent.py](agent.py)
- Personaliza los prompts para tu caso de uso
- Agrega nuevas herramientas (tools)

---

**¿Necesitas ayuda?** Consulta la [documentación de ADK](https://google.github.io/adk-docs/)
