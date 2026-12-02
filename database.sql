CREATE DATABASE IF NOT EXISTS calculadora_ifrj;

USE calculadora_ifrj;

CREATE TABLE IF NOT EXISTS calculos (
    id_calculo INT NOT NULL AUTO_INCREMENT,
    tipo VARCHAR(30) NOT NULL,
    data_hora DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fator_emissao DECIMAL(12,8) NOT NULL,
    emissao_co2 DECIMAL(12,4) NOT NULL,
    PRIMARY KEY (id_calculo)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS calculo_energia (
    id_calculo INT NOT NULL,
    consumo_kwh DECIMAL(12,4) NOT NULL,
    PRIMARY KEY (id_calculo),
    FOREIGN KEY (id_calculo)
        REFERENCES calculos(id_calculo)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS calculo_ar_condicionado (
    id_calculo INT NOT NULL,
    potencia_total_w DECIMAL(12,2) NOT NULL,
    horas_mes DECIMAL(10,2) NOT NULL,
    consumo_kwh DECIMAL(12,4) NOT NULL,
    PRIMARY KEY (id_calculo),
    FOREIGN KEY (id_calculo)
        REFERENCES calculos(id_calculo)
) ENGINE=InnoDB;