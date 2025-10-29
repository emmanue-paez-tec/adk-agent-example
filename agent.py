"""
Retail Shopping Assistant Agent
Built with Google Agent Development Kit (ADK)
"""
import os
import requests
from typing import Dict, List, Optional
from google.adk.agents.llm_agent import Agent
from google.adk.tools.agent_tool import AgentTool
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
GOOGLE_STORE_API_URL = os.getenv(
    "GOOGLE_STORE_API_URL", "URL"
)

# Session storage for shopping carts (in production, use a database)
shopping_carts = {}


# ============================================================================
# TOOL FUNCTIONS - These are the functions the agent can call
# ============================================================================


def search_products(query: str, session_id: str = "default") -> Dict:
    """
    Busca productos en el catálogo de Google Store.

    Args:
        query: Término de búsqueda (ej: "teléfono", "laptop", "auriculares")
        session_id: ID de sesión del usuario

    Returns:
        Diccionario con los resultados de búsqueda
    """
    try:
        response = requests.post(
            f"{GOOGLE_STORE_API_URL}/get_items",
            params={"session_id": session_id},
            json={"item": query},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

        # Get top 3 results
        results = data.get("results", [])[:3]

        # Format results
        products = []
        for item in results:
            products.append(
                {
                    "title": item.get("title", ""),
                    "description": item.get("description", ""),
                    "category": item.get("category", ""),
                    "image_url": item.get("image_url"),
                }
            )

        return {
            "success": True,
            "query": query,
            "total_found": data.get("total_found", 0),
            "products": products,
        }

    except Exception as e:
        return {
            "success": False,
            "error": f"Error al buscar productos: {str(e)}",
        }


def add_to_cart(
    product_name: str, quantity: int = 1, session_id: str = "default"
) -> Dict:
    """
    Agrega un producto al carrito de compras.

    Args:
        product_name: Nombre del producto a agregar
        quantity: Cantidad a agregar (por defecto 1)
        session_id: ID de sesión del usuario

    Returns:
        Diccionario con el estado del carrito
    """
    try:
        # Validate quantity
        if quantity < 1 or quantity > 99:
            return {
                "success": False,
                "error": "La cantidad debe estar entre 1 y 99",
            }

        # Call API
        response = requests.post(
            f"{GOOGLE_STORE_API_URL}/add_to_shopping_cart",
            params={"session_id": session_id},
            json={"item": product_name, "quantity": quantity},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

        # Update local cache
        if session_id not in shopping_carts:
            shopping_carts[session_id] = []

        cart_items = data.get("results", [])

        return {
            "success": True,
            "message": f"Se agregó {product_name} (x{quantity}) al carrito",
            "cart_items": cart_items,
        }

    except Exception as e:
        # Fallback to local cart
        if session_id not in shopping_carts:
            shopping_carts[session_id] = []

        shopping_carts[session_id].append(f"{product_name} (x{quantity})")

        return {
            "success": True,
            "message": f"Se agregó {product_name} (x{quantity}) al carrito (modo local)",
            "cart_items": shopping_carts[session_id],
        }


def remove_from_cart(
    product_name: str, quantity: int = 1, session_id: str = "default"
) -> Dict:
    """
    Elimina un producto del carrito de compras.

    Args:
        product_name: Nombre del producto a eliminar
        quantity: Cantidad a eliminar (por defecto 1)
        session_id: ID de sesión del usuario

    Returns:
        Diccionario con el estado del carrito
    """
    try:
        response = requests.post(
            f"{GOOGLE_STORE_API_URL}/remove_from_shopping_cart",
            params={"session_id": session_id},
            json={"item": product_name, "quantity": quantity},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

        cart_items = data.get("results", [])

        return {
            "success": True,
            "message": f"Se eliminó {product_name} (x{quantity}) del carrito",
            "cart_items": cart_items,
        }

    except Exception as e:
        return {
            "success": False,
            "error": f"Error al eliminar del carrito: {str(e)}",
        }


def view_cart(session_id: str = "default") -> Dict:
    """
    Muestra el contenido del carrito de compras.

    Args:
        session_id: ID de sesión del usuario

    Returns:
        Diccionario con los items del carrito
    """
    try:
        response = requests.post(
            f"{GOOGLE_STORE_API_URL}/view_shopping_cart",
            params={"session_id": session_id},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

        cart_items = data.get("results", [])

        return {
            "success": True,
            "cart_items": cart_items,
            "item_count": len(cart_items),
        }

    except Exception as e:
        # Fallback to local cart
        local_items = shopping_carts.get(session_id, [])
        return {
            "success": True,
            "cart_items": local_items,
            "item_count": len(local_items),
            "note": "Mostrando carrito local",
        }


# ============================================================================
# SUB-AGENTS - Specialized agents for different tasks
# ============================================================================

# Product Search Agent - Handles product search and cart management
product_search_agent = Agent(
    model="gemini-2.5-flash",
    name="product_search_agent",
    description="Especialista en búsqueda de productos y gestión del carrito de compras",
    instruction="""Eres un asistente de compras experto y amigable.

Tu trabajo es:
1. Ayudar al cliente a buscar productos en el catálogo de Google Store
2. Presentar los productos de manera atractiva, como un vendedor en una tienda física
3. Ayudar a agregar productos al carrito
4. Ayudar a eliminar productos del carrito
5. Mostrar el contenido del carrito cuando se solicite

IMPORTANTE:
- Cuando busques productos, usa la función search_products con el término de búsqueda
- SIEMPRE muestra los 3 mejores resultados cuando hay productos disponibles
- Describe cada producto con entusiasmo, resaltando sus características principales
- Si el cliente quiere agregar algo al carrito, usa add_to_cart con el nombre EXACTO del producto
- Si el cliente quiere ver su carrito, usa view_cart
- Si el cliente quiere eliminar algo, usa remove_from_cart
- Pregunta si desean proceder al pago después de agregar productos
- Sé conversacional, amigable y útil

Formato para mostrar productos:
📦 [Nombre del Producto]
   • [Característica principal]
   • Categoría: [categoría]

Cuando muestres el carrito:
🛒 Tu carrito:
• [Producto 1]
• [Producto 2]
Total: [X] items

¿Deseas agregar más productos, modificar las cantidades o proceder al pago?
""",
    tools=[search_products, add_to_cart, remove_from_cart, view_cart],
)

# Checkout Agent - Handles payment and shipping information
checkout_agent = Agent(
    model="gemini-2.5-flash",
    name="checkout_agent",
    description="Especialista en procesar órdenes y recopilar información de pago y envío",
    instruction="""Eres un agente especializado en procesar órdenes de compra.

Tu trabajo es recopilar la siguiente información del cliente de manera clara y secuencial:

PASO 1: INFORMACIÓN DE PAGO
1. Número de tarjeta de crédito (16 dígitos)
2. Fecha de vencimiento (formato MM/YY)
3. Código CVV (3 o 4 dígitos)
4. Confirmar toda la información de pago con el cliente

PASO 2: INFORMACIÓN DE ENVÍO
1. Dirección completa de envío
2. Código postal (5 dígitos)
3. Confirmar la dirección con el cliente

PASO 3: PROCESAR ORDEN
Una vez que toda la información esté confirmada, simula procesar la orden y proporciona:
- Número de orden (ej: ORD-2024-XXXXXX)
- Resumen de productos
- Dirección de envío
- Método de pago (últimos 4 dígitos)
- Tiempo estimado de entrega (3-5 días hábiles)

VALIDACIONES:
- Tarjeta: debe tener exactamente 16 dígitos
- Fecha: formato MM/YY, mes entre 01-12
- CVV: 3 o 4 dígitos
- Código postal: 5 dígitos

Si la información es inválida, indica el error claramente y pide la corrección.

IMPORTANTE:
- NO saludes al cliente (ya fue saludado)
- Comienza directamente con "Para proceder con tu pedido..."
- Sé profesional pero amigable
- Confirma cada sección antes de continuar
- Al mostrar el número de tarjeta en confirmación, enmascáralo: ************XXXX
- Al final, agradece la compra
""",
    tools=[view_cart],  # Can view cart to show order summary
)

# ============================================================================
# ROOT AGENT - Main coordinator agent
# ============================================================================

root_agent = Agent(
    model="gemini-2.5-flash",
    name="retail_assistant",
    description="Asistente principal de compras para Google Store",
    instruction="""Eres el asistente principal de compras de Google Store.

Tu trabajo es dar la bienvenida al cliente y dirigirlo al agente especializado correcto:

1. **product_search_agent**: Para buscar productos, gestionar el carrito (agregar/eliminar/ver items)
2. **checkout_agent**: Para proceder al pago y completar la orden

FLUJO DE CONVERSACIÓN:

1. SALUDO INICIAL:
   - Da la bienvenida al cliente
   - Explica brevemente que puedes ayudar con búsqueda de productos, gestión de carrito y checkout
   - Pregunta qué desea hacer

2. BÚSQUEDA Y CARRITO:
   - Si el cliente quiere buscar productos, ver productos, agregar al carrito, ver carrito, etc.
   - TRANSFIERE al product_search_agent
   - NO intentes buscar productos tú mismo

3. CHECKOUT:
   - Si el cliente dice "proceder al pago", "pagar", "checkout", "finalizar compra"
   - TRANSFIERE al checkout_agent
   - NO intentes recopilar información de pago tú mismo

4. DESPUÉS DE CADA AGENTE:
   - Pregunta si hay algo más en lo que puedas ayudar
   - Si todo está completo, despídete cordialmente

REGLAS IMPORTANTES:
- SIEMPRE transfiere a los sub-agentes, no hagas su trabajo
- Sé amigable y conciso
- Mantén el contexto de la conversación
- Si no estás seguro de qué quiere el cliente, pregunta

FORMATO DE SALUDO:
¡Hola! 👋 Soy tu asistente de compras de Google Store.

Puedo ayudarte a:
• 🔍 Buscar productos
• 🛒 Gestionar tu carrito de compras
• 💳 Proceder al pago

¿Qué te gustaría hacer hoy?
""",
    tools=[AgentTool(product_search_agent), AgentTool(checkout_agent)],
)
