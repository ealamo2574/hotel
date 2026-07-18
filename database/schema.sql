-- schema.sql
-- Esquema completo de la base de datos del hotel

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'client'
);

CREATE TABLE IF NOT EXISTS habitacion (
    id_habitacion SERIAL PRIMARY KEY,
    numero INTEGER UNIQUE NOT NULL,
    capacidad INTEGER NOT NULL CHECK (capacidad > 0),
    tipo VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS cliente (
    id_cliente SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    edad INTEGER NOT NULL CHECK (edad >= 0),
    user_id INTEGER REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS reserva (
    id_reserva SERIAL PRIMARY KEY,
    id_cliente INTEGER NOT NULL REFERENCES cliente(id_cliente),
    id_habitacion INTEGER NOT NULL REFERENCES habitacion(id_habitacion),
    fecha_inicio DATE NOT NULL,
    fecha_fin DATE NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'pending',
    user_id INTEGER REFERENCES users(id),
    CONSTRAINT check_fechas CHECK (fecha_fin > fecha_inicio)
);

CREATE INDEX IF NOT EXISTS idx_cliente_user_id ON cliente(user_id);
CREATE INDEX IF NOT EXISTS idx_reserva_user_id ON reserva(user_id);
CREATE INDEX IF NOT EXISTS idx_reserva_fechas ON reserva(fecha_inicio, fecha_fin);
CREATE INDEX IF NOT EXISTS idx_reserva_status ON reserva(status);
