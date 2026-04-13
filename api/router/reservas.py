from fastapi import APIRouter
from schemas.reserva import ReservaCreate

router = APIRouter(prefix="/reservas", tags=["Reservas"])


@router.post("")
def criar_reserva_route(data: ReservaCreate):
    return criar_reserva(data)


@router.get("")
def listar_reservas_route():
    return listar_reservas()


@router.get("/usuario/{usuario_id}")
def listar_reservas_usuario_route(usuario_id: int):
    return listar_reservas_usuario(usuario_id)


@router.get("/{reserva_id}")
def buscar_reserva_route(reserva_id: int):
    return buscar_reserva(reserva_id)


@router.put("/{reserva_id}/cancelar")
def cancelar_reserva_route(reserva_id: int):
    return cancelar_reserva(reserva_id)


@router.put("/{reserva_id}/finalizar")
def finalizar_reserva_route(reserva_id: int, hora_atual: str):
    return finalizar_reserva(reserva_id,hora_atual)