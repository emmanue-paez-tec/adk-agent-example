# 🛍️ Retail Shopping Assistant - Google ADK

Agente conversacional de retail desarrollado con **Google Agent Development Kit (ADK)** que ayuda a los clientes a buscar productos, gestionar su carrito de compras y proceder al checkout.

## ✨ Características

- 🔍 **Búsqueda Inteligente de Productos**: Usa NLU para entender consultas en lenguaje natural
- 🛒 **Gestión de Carrito**: Agregar, eliminar y visualizar productos
- 💳 **Checkout Completo**: Recopilación de información de pago y envío con validaciones
- 🤖 **Multi-Agente**: Arquitectura modular con agentes especializados
- 🧠 **Powered by Gemini**: Usa Google Gemini para procesamiento de lenguaje natural
- 🌐 **API Real**: Integración con API de demostración de Google Store

## 🏗️ Arquitectura

El agente está compuesto por 3 agentes especializados que trabajan en conjunto:

```
┌─────────────────────────────────────────────┐
│         ROOT AGENT (Coordinador)            │
│  - Saluda y enruta al agente correcto       │
│  - Mantiene el contexto de la conversación  │
└──────────────┬──────────────────────────────┘
               │
       ┌───────┴────────┐
       │                │
       ▼                ▼
┌──────────────┐  ┌──────────────┐
│   PRODUCT    │  │   CHECKOUT   │
│    SEARCH    │  │    AGENT     │
│    AGENT     │  │              │
│              │  │              │
│ • Buscar     │  │ • Recopilar  │
│ • Agregar    │  │   pago       │
│ • Eliminar   │  │ • Recopilar  │
│ • Ver carrito│  │   envío      │
│              │  │ • Procesar   │
└──────────────┘  └──────────────┘
       │                │
       └────────┬───────┘
                ▼
         ┌──────────────┐
         │    TOOLS     │
         │              │
         │ • search_    │
         │   products   │
         │ • add_to_    │
         │   cart       │
         │ • remove_    │
         │   from_cart  │
         │ • view_cart  │
         └──────────────┘
```

### Agentes

1. **Root Agent** (`retail_assistant`)
   - Agente principal que coordina la conversación
   - Enruta las solicitudes a los agentes especializados
   - Mantiene el flujo de conversación

2. **Product Search Agent** (`product_search_agent`)
   - Especializado en búsqueda de productos
   - Gestiona el carrito de compras
   - Presenta productos de manera atractiva

3. **Checkout Agent** (`checkout_agent`)
   - Especializado en procesar órdenes
   - Recopila información de pago y envío
   - Valida datos y genera confirmaciones

### Tools (Herramientas)

Cada agente tiene acceso a herramientas (funciones Python) que puede llamar:

- `search_products(query, session_id)`: Busca productos en el catálogo
- `add_to_cart(product_name, quantity, session_id)`: Agrega productos al carrito
- `remove_from_cart(product_name, quantity, session_id)`: Elimina productos
- `view_cart(session_id)`: Muestra el contenido del carrito

## 📋 Prerequisitos

- Python 3.10 o superior
- Clave de API de Google Gemini
- (Opcional) Cuenta de Google Cloud para despliegue

## 🚀 Instalación

### 1. Clonar o descargar el proyecto

```bash
cd retail-adk-python
```

### 2. Crear entorno virtual

```bash
python -m venv .venv

# En Windows
.venv\Scripts\activate

# En macOS/Linux
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar API Key

Copia el archivo de ejemplo:

```bash
# En Windows
copy .env.example .env

# En macOS/Linux
cp .env.example .env
```

Edita `.env` y agrega tu clave de API de Google:

```
GOOGLE_API_KEY=tu_api_key_aqui
```

**IMPORTANTE**: El Google ADK automáticamente lee la API key desde las variables de entorno. NO necesitas pasar `api_key` como parámetro al crear los agentes.

**¿Cómo obtener tu API Key?**
1. Ve a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Haz clic en "Create API Key"
3. Copia la clave y pégala en el archivo `.env`

## 🎮 Uso

### Modo CLI (Línea de Comandos)

Para probar el agente en la terminal:

```bash
python run.py
```

Esto iniciará una sesión interactiva donde puedes conversar con el agente.

**Alternativa**: Si tienes el CLI de ADK instalado globalmente:
```bash
adk run
```

### Modo Web (requiere adk CLI)

Para usar la interfaz web:

```bash
adk web --port 8000
```

Luego abre tu navegador en `http://localhost:8000`

## 💬 Ejemplos de Conversación

### Ejemplo 1: Búsqueda y Compra

```
👤 Usuario: Hola
🤖 Agente: ¡Hola! 👋 Soy tu asistente de compras de Google Store.

         Puedo ayudarte a:
         • 🔍 Buscar productos
         • 🛒 Gestionar tu carrito de compras
         • 💳 Proceder al pago

         ¿Qué te gustaría hacer hoy?

👤 Usuario: Estoy buscando un teléfono
🤖 Agente: [Transfiere a product_search_agent]

         ¡Perfecto! Déjame buscar los mejores teléfonos para ti...

         Encontré estos 3 productos que podrían interesarte:

         1. 📦 Google Pixel 8 Pro
            • Pantalla OLED de 6.7"
            • Cámara avanzada con IA
            • Procesador Google Tensor G3
            • Categoría: Smartphones

         2. 📦 Google Pixel 8
            • Pantalla OLED de 6.2"
            • Excelente rendimiento
            • Categoría: Smartphones

         3. 📦 Google Pixel 7a
            • Gran relación calidad-precio
            • Cámara de 64MP
            • Categoría: Smartphones

         ¿Te interesa alguno de estos o deseas buscar algo más específico?

👤 Usuario: Me interesa el Pixel 8 Pro, agrégalo al carrito
🤖 Agente: ¡Excelente elección! He agregado el Google Pixel 8 Pro a tu carrito.

         🛒 Tu carrito:
         • Google Pixel 8 Pro (x1)

         ¿Deseas agregar más productos o proceder al pago?

👤 Usuario: Proceder al pago
🤖 Agente: [Transfiere a checkout_agent]

         Para proceder con tu pedido, necesito recopilar algunos datos.
         Por favor, proporciona el número de tu tarjeta de crédito (16 dígitos).

👤 Usuario: 4532123456789012
🤖 Agente: Gracias. ¿Cuál es la fecha de vencimiento de tu tarjeta? (formato MM/YY)

👤 Usuario: 12/26
🤖 Agente: Perfecto. Por favor, proporciona el código CVV (3 o 4 dígitos).

👤 Usuario: 123
🤖 Agente: Déjame confirmar la información de tu tarjeta:

         💳 Información de pago:
         • Número de tarjeta: ************9012
         • Fecha de vencimiento: 12/26
         • CVV: ***

         ¿Es correcta esta información?

👤 Usuario: Sí
🤖 Agente: Excelente. ¿Cuál es tu dirección completa de envío?

👤 Usuario: Avenida Reforma 123, Ciudad de México
🤖 Agente: ¿Cuál es tu código postal?

👤 Usuario: 06600
🤖 Agente: Déjame confirmar tu dirección:

         📍 Dirección de envío:
         Avenida Reforma 123, Ciudad de México
         Código postal: 06600

         ¿Es correcta esta dirección?

👤 Usuario: Sí
🤖 Agente: ¡Perfecto! He procesado tu orden exitosamente. 🎉

         📦 Resumen de tu pedido:

         Productos:
         • Google Pixel 8 Pro (x1)

         Dirección de envío:
         Avenida Reforma 123, Ciudad de México, 06600

         Método de pago:
         Tarjeta terminada en 9012

         Número de orden: #ORD-2024-458291
         Fecha estimada de entrega: 3-5 días hábiles

         Recibirás un correo de confirmación con los detalles.
         ¡Gracias por tu compra! 🙏
```

### Ejemplo 2: Gestión de Carrito

```
👤 Usuario: ¿Qué tengo en mi carrito?
🤖 Agente: 🛒 Tu carrito:
         • Google Pixel 8 Pro (x1)
         • Pixel Buds Pro (x1)

         Total: 2 items

         ¿Deseas modificar algo o proceder al pago?

👤 Usuario: Quita los auriculares
🤖 Agente: He eliminado Pixel Buds Pro del carrito.

         🛒 Tu carrito actualizado:
         • Google Pixel 8 Pro (x1)
```

## 🔧 Configuración Avanzada

### Cambiar el Modelo de LLM

Por defecto, el agente usa `gemini-2.5-flash`. Para cambiar a otro modelo, edita `agent.py`:

```python
root_agent = Agent(
    model="gemini-1.5-pro",  # Cambia aquí
    name="retail_assistant",
    # ...
)
```

Modelos disponibles:
- `gemini-2.5-flash` (Rápido, recomendado)
- `gemini-1.5-pro` (Más preciso)
- `gemini-1.5-flash` (Balanceado)

### Personalizar Instrucciones

Cada agente tiene un campo `instruction` que puedes modificar para cambiar su comportamiento:

```python
product_search_agent = Agent(
    # ...
    instruction="""
    Tu nuevo prompt personalizado aquí...
    """,
    # ...
)
```

### Agregar Nuevas Herramientas

Para agregar nuevas funcionalidades, define una función Python y agrégala a `tools`:

```python
def get_product_reviews(product_name: str) -> Dict:
    """Obtiene reseñas de un producto"""
    # Tu implementación aquí
    return {"reviews": [...]}

product_search_agent = Agent(
    # ...
    tools=[search_products, add_to_cart, view_cart, get_product_reviews],
)
```

## 📁 Estructura del Proyecto

```
retail-adk-python/
├── agent.py              # Definición principal del agente
├── __init__.py           # Archivo de inicialización del paquete
├── requirements.txt      # Dependencias de Python
├── .env.example          # Plantilla de variables de entorno
├── .env                  # Variables de entorno (no incluir en git)
└── README.md             # Este archivo
```

## 🧪 Testing

Para probar conversaciones específicas:

```bash
adk run
```

Luego prueba estos escenarios:

1. **Flujo completo**:Saludo → Búsqueda → Agregar al carrito → Checkout

2. **Gestión de carrito**:
   - "¿Qué tengo en mi carrito?"
   - "Quita X del carrito"

3. **Validaciones**:
   - Intenta usar un número de tarjeta inválido
   - Usa un código postal incorrecto

## 🚀 Despliegue

### Opción 1: Cloud Run (Google Cloud)

```bash
# 1. Construir imagen Docker
docker build -t retail-agent .

# 2. Subir a Google Container Registry
docker tag retail-agent gcr.io/YOUR_PROJECT/retail-agent
docker push gcr.io/YOUR_PROJECT/retail-agent

# 3. Desplegar en Cloud Run
gcloud run deploy retail-agent \
  --image gcr.io/YOUR_PROJECT/retail-agent \
  --platform managed \
  --region us-central1 \
  --set-env-vars GOOGLE_API_KEY=your_key
```

### Opción 2: Vertex AI Agent Engine

Sigue la [guía de despliegue](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy/adk) de Google Cloud.

## 🔍 Solución de Problemas

### Error: "No .env file found"

**Solución**:
```bash
# En Windows
copy .env.example .env

# En macOS/Linux
cp .env.example .env
```
Luego edita el archivo `.env` y agrega tu API key.

### Error: "Extra inputs are not permitted" con api_key

**Causa**: Intentaste pasar `api_key` como parámetro al constructor `Agent()`.

**Solución**: El Google ADK lee automáticamente la API key desde las variables de entorno. Asegúrate de que tu archivo `.env` contiene `GOOGLE_API_KEY=tu_clave` y elimina cualquier parámetro `api_key` del código.

### Error: "Connection timeout" al buscar productos

**Solución**: Verifica tu conexión a internet. El API endpoint puede estar temporalmente no disponible.

### El agente no entiende mis mensajes

**Solución**:
- Verifica que estás usando `gemini-2.5-flash` o superior
- Revisa los prompts en `instruction` de cada agente
- Intenta ser más específico en tus solicitudes

### Error al instalar google-adk

**Solución**:
```bash
pip install --upgrade pip
pip install google-adk
```

## 📚 Recursos Adicionales

- [Documentación de Google ADK](https://google.github.io/adk-docs/)
- [API Reference](https://google.github.io/adk-docs/api-reference/python/)
- [Guía de Desarrollo](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-development-kit/quickstart)
- [Ejemplos de ADK](https://github.com/google/adk-python/tree/main/examples)

## 🤝 Contribuciones

Este es un proyecto de demostración basado en el agente exportado de Google Conversational Agents.

## 📝 Licencia

Este proyecto es solo para fines educativos y de demostración.

## 🙏 Créditos

- Desarrollado con [Google Agent Development Kit (ADK)](https://github.com/google/adk-python)
- Powered by Google Gemini
- API de demostración de Google Store

---

**¿Preguntas o problemas?** Consulta la [documentación oficial de ADK](https://google.github.io/adk-docs/)
