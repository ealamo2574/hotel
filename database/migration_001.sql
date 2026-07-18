-- migration_001.sql
-- Agrega relacion entre usuarios del sistema (users) y las tablas cliente/reserva
-- Ejecutar: psql -U postgres -d hotel_database -f migration_001.sql

BEGIN;

-- 1. Agregar columna user_id a cliente (nullable = clientes creados por invitados)
ALTER TABLE cliente
  ADD COLUMN IF NOT EXISTS user_id INTEGER REFERENCES users(id);

-- 2. Agregar columna user_id a reserva (nullable = reservas hechas por invitados)
ALTER TABLE reserva
  ADD COLUMN IF NOT EXISTS user_id INTEGER REFERENCES users(id);

-- 3. Indices para consultas frecuentes
CREATE INDEX IF NOT EXISTS idx_cliente_user_id ON cliente(user_id);
CREATE INDEX IF NOT EXISTS idx_reserva_user_id ON reserva(user_id);

COMMIT;
