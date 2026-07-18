-- seed.sql
-- Datos de prueba para la base de datos del hotel

INSERT INTO habitacion (numero, capacidad, tipo) VALUES
    (101, 2, 'simple'),
    (102, 2, 'simple'),
    (103, 2, 'simple'),
    (201, 2, 'doble'),
    (202, 2, 'doble'),
    (203, 3, 'doble'),
    (301, 3, 'suite'),
    (302, 4, 'suite'),
    (303, 4, 'suite')
ON CONFLICT (numero) DO NOTHING;
