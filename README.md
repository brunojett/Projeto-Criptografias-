Projeto Integrador — Segurança da Informação

Sobre o projeto

Este projeto foi desenvolvido como parte das atividades acadêmicas da disciplina de Segurança da Informação. Seu objetivo é colocar em prática conceitos relacionados à proteção de dados, autenticação de usuários, criptografia, análise de redes e auditoria de segurança.

O projeto foi dividido em quatro entregas, cada uma abordando uma área importante da segurança da informação, utilizando ferramentas e tecnologias para demonstrar os conceitos estudados.

Objetivos gerais

- Compreender e aplicar conceitos de segurança da informação.
- Implementar mecanismos de proteção e verificação de dados.
- Desenvolver um sistema de autenticação segura.
- Identificar portas abertas e serviços disponíveis em uma máquina.
- Analisar aplicações e verificar possíveis problemas de segurança.
- Aplicar boas práticas de desenvolvimento seguro.

---

Entrega 1 — Assinatura Digital

Objetivo: desenvolver uma aplicação em Python capaz de gerar e verificar assinaturas digitais.

Tecnologias utilizadas

- Python
- Ed25519
- Criptografia de chave pública e privada

Funcionalidades

- Gerar um par de chaves criptográficas.
- Proteger a chave privada com senha.
- Assinar arquivos digitalmente.
- Verificar a autenticidade de uma assinatura.
- Simular adulteração de arquivos para verificar a integridade.

Resultado

A aplicação demonstra como assinaturas digitais podem garantir a autenticidade e a integridade de arquivos, permitindo identificar alterações realizadas após a assinatura.

---

Entrega 2 — Hash e Autenticação Segura

Objetivo: desenvolver um sistema de cadastro e login utilizando armazenamento seguro de senhas.

Tecnologias utilizadas

- Python
- SQLite
- Argon2id
- Biblioteca "argon2-cffi"

Funcionalidades

- Cadastrar usuários.
- Solicitar confirmação de senha durante o cadastro.
- Gerar hashes das senhas utilizando Argon2id.
- Armazenar os hashes em um banco de dados SQLite.
- Realizar autenticação de usuários.
- Ocultar as senhas digitadas utilizando "getpass()".

Resultado

O sistema não armazena as senhas originais dos usuários. Em vez disso, utiliza o Argon2id para gerar hashes, permitindo verificar as senhas durante o login sem precisar armazená-las em texto puro.

---

Entrega 3 — Varredura de Portas com Nmap

Objetivo: realizar uma análise das portas de rede de um computador, identificando portas abertas, fechadas e possíveis serviços associados.

Tecnologias utilizadas

- Nmap
- Windows 11
- VS Code

Comando utilizado

nmap -sV 127.0.0.1

O endereço "127.0.0.1" representa o próprio computador (localhost).

Resultados

Na varredura realizada, foram analisadas 1.000 portas TCP:

- 5 portas abertas.
- 995 portas fechadas.

Portas identificadas

Porta| Serviço identificado
135/tcp| MSRPC
445/tcp| Microsoft-DS (possível SMB)
6666/tcp| IRC (não confirmado)
8080/tcp| HTTP Proxy (não confirmado)
10000/tcp| SNET Sensor Management (não confirmado)

Resultado

A atividade permitiu identificar serviços disponíveis no computador e compreender como uma varredura de portas pode auxiliar na análise da exposição de uma máquina na rede.

---

Entrega 4 — Auditoria de Segurança

Objetivo: analisar a aplicação de cadastro e autenticação desenvolvida na Entrega 2, verificando práticas de segurança e possíveis problemas.

Ferramentas utilizadas

- Bandit
- pip-audit
- OWASP
- ISO/IEC 27002:2022

Atividades realizadas

- Análise manual do código-fonte.
- Auditoria das dependências utilizadas.
- Revisão dos mecanismos de autenticação e criptografia.
- Revisão do gerenciamento de segredos.
- Identificação e documentação de oportunidades de melhoria.
- Implementação de pelo menos duas melhorias verificáveis.
- Verificação das alterações realizadas.
- Classificação dos achados utilizando referências de segurança.
