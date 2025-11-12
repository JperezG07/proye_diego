from pydantic import BaseModel

from app.schemas.usuarios import RetornoUsuario;

class ResponseLogin(BaseModel):
    user: RetornoUsuario
    access_token: str
