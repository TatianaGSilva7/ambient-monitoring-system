USE cadastro_registros;

CREATE TABLE IF NOT EXISTS registros (

    id INT NOT NULL AUTO_INCREMENT,

    temperatura VARCHAR(120) NOT NULL,

    umidade VARCHAR(120) NOT NULL

    PRIMARY KEY (id)
);


INSERT INTO registros (temperatura, umidade)
VALUES (
    '45',
    '78'


);