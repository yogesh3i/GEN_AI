from fastapi import FastAPI
from fastapi import Request
import uvicorn

app = FastAPI(
    title="The Swiggy ordering service",
    description=(
        "This service is utilised to place the orders"
        "Orders are placed and handede over to the shipping service."
    ),
    version="0.1",
    docs_url="/docs", # keeps the documentation of the API
    redoc_url="/redoc", # advance version of doc. jsut more eligant.
    openapi_url="/openapi_url" # some paid frameworks keeps this documentation.
    

)

# adding the routes 
@app.get("/")
def order_service():
    """This service get the order and process it."""

    return {
        "message":"Welcome ! Dont worry your order is almost ready",
        "status":"Healthy"
    }

@app.get("/about")
def about_service():
    """The service tells about the overall functionality of the service."""
    return {
        "message":"The service is for Swiggy order processing",
        "status":"Healthy"
    }

# adding more routes 
@app.get("/orders")
def list_orders():
    """List down all the recent orders"""

    return {
        "orders":[
            {"id":1,"item":"Rajastani Thali","status":"Delivered"},
            {"id":2,"item":"Misal Paw","status":"Preparing"},
            {"id":1,"item":"Mug dal Halwa","status":"Just reah to outlet"},
        ]
    }

@app.get("/orders/status")

def order_status():

    """Returns the orders details"""
    return {
        "total_orders":"23343",
        "most_ordered_city":"Nagpur"
    }

@app.get("/debug/request_info")

# lets define async function 
async def request_info(request: Request):
    """Insepct the raw request object"""

    return {
        "method": request.method,
        "url":str(request.url),
        "headers":dict(request.headers),
        "path_params": request.path_params,
        "query_parrams":dict(request.query_params)
        }

# To make the Swagger UI more informative we can make the below changes and mods. 
@app.get(
    "orders/active",
    summary="Get the active orders.",
    description=("Returns all the active orders."),
    tags=["Orders"],# the tags group the request togather.
    response_description="List of active ordersobject",
    deprecated=False
)
def get_Active_order():
    """The actie orders"""
    return{
        "active_orders":[
            {"id":1,"item":"Dosa","status":"out_for delivery"}
        ]
    }

@app.get(
    "delhi/restaurants",
    summary="All the restos in Delhi",
    description=("List of restros in Delhi"),
    tags=["Restaurants"]
)
def Delhi_restaurants():
    """Returns all the restaurants names only from Delhi listed in Swiggy """
    return {
        "Restaurants":[
            {"1":"Dhada","2":"Hotel Chai","3":"Chole Bhature"}
        ]
    }