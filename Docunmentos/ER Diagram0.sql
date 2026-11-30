create database if not exists diario_raul;

use diario_raul;

CREATE TABLE tb_cadastros (
 login VARCHAR(100) NOT NULL PRIMARY KEY,
 senha VARCHAR(10)
);


CREATE TABLE tb_diario (
 id_diario INT NOT NULL PRIMARY KEY,
 titulo VARCHAR(100),
 data DATE,
 conteudo VARCHAR(1000),
 login VARCHAR(100) NOT NULL,

 FOREIGN KEY (login) REFERENCES tb_cadastros (login)
);


