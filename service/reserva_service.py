from domain.usuario import Usuario
from domain.sala import Sala
from domain.reserva import Reserva
from repositories.memory import db


def criar_usuario(nome: str, email: str):
    usuario=Usuario(nome,email)
    db.usuarios.[usuario.codigo]=usuario
    return usuario
    

def listar_usuarios(codigo:int):
    return list(db.usuarios.values())


def criar_sala(nome: str, capacidade: int, bloco: str):
    sala=Sala(nome,capacidade,bloco)
    db.salas.[sala.codigo]=sala
    return sala

def listar_salas():
    return list(db.salas.values())


def criar_reserva(usuario_id: int, sala_id: int, data: str, hora_inicio: str, hora_fim: str):
    reserva=Reserva(usuario_id,sala_id,data,hora_inicio,hora_fim)
    db.reservas.[reserva.id]=reserva
    return reserva

def listar_reservas():
    return list(db.reservas.values())


def listar_reservas_usuario(usuario_id: int):
    reserva=db.reservas.usuario_id.get(usuario_id)
    return reserva
    


def buscar_reserva(reserva_id: int):
    reserva=db.reserva.get(reserva_id)


def cancelar_reserva(reserva_id: int):
    reserva=db.reserva.get(reserva_id)
    reserva.status="canceled"
    return reserva


def finalizar_reserva(reserva_id: int, hora_atual: str):
    reserva=db.reserva.get(reserva_id)
    reserva.status="finished"
    reserva.hora_fim=hora_atual
    return reserva