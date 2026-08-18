CREATE USER 'replic'@'%' IDENTIFIED BY 'replpassword';
GRANT REPLICATION SLAVE ON *.* TO 'replic'@'%';
FLUSH PRIVILEGES;

SHOW BINARY LOG STATUS;

CREATE SCHEMA testedb;
USE testedb;

CREATE TABLE cadastro (id INT PRIMARY KEY AUTO_INCREMENT, nome VARCHAR(255));

INSERT INTO cadastro(nome) VALUES('Maria');
INSERT INTO cadastro(nome) VALUES('João');

UPDATE cadastro SET nome = 'Mariah' WHERE nome like 'Maria';

DELETE FROM cadastro WHERE nome like 'João';

ALTER TABLE cadastro ADD COLUMN email VARCHAR(255);

CREATE INDEX idx_cadastro_email ON cadastro (email);



