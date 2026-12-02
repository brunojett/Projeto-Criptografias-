# ENTREGA 4 — AUDITORIA DE SEGURANÇA DE APLICAÇÃO

## 1. Introdução

Esta etapa teve como objetivo realizar uma auditoria de segurança no projeto de autenticação desenvolvido na Entrega 2, utilizando ferramentas para analisar o código-fonte e verificar possíveis vulnerabilidades nas dependências utilizadas.

A aplicação foi desenvolvida em Python, utilizando SQLite para armazenamento dos usuários e Argon2id para proteção das senhas.

## 2. Objetivo da auditoria

O objetivo foi identificar possíveis problemas de segurança, avaliar a implementação da autenticação e realizar melhorias para aumentar a proteção das informações dos usuários.

Também foram utilizadas ferramentas automatizadas para verificar padrões de código potencialmente inseguros e vulnerabilidades conhecidas nas bibliotecas utilizadas.

## 3. Ferramentas utilizadas

Foram utilizadas as seguintes ferramentas:

- **Bandit:** ferramenta de análise estática de segurança para código Python. Verifica padrões de programação que podem representar riscos.
- **pip-audit:** ferramenta utilizada para verificar se as dependências do projeto possuem vulnerabilidades de segurança conhecidas.
- **Python:** linguagem utilizada no desenvolvimento da aplicação.
- **SQLite:** banco de dados utilizado para armazenar os usuários e seus hashes de senha.
- **Argon2id:** algoritmo utilizado para gerar hashes seguros das senhas.

## 4. Análise de segurança

### 4.1. Análise com Bandit

Foi realizada uma análise dos arquivos `main.py` e `autenticacao.py` utilizando o comando:

```bash
py -m bandit main.py autenticacao.py
```

**Resultado obtido:**

- 98 linhas de código analisadas.
- 0 problemas de severidade baixa.
- 0 problemas de severidade média.
- 0 problemas de severidade alta.
- Nenhum problema identificado pela ferramenta.

O resultado indica que o Bandit não encontrou padrões de código considerados inseguros nos arquivos analisados.

### 4.2. Análise das dependências com pip-audit

Foi utilizada a ferramenta pip-audit para verificar possíveis vulnerabilidades conhecidas nas dependências declaradas no arquivo `requirements.txt`.

Comando utilizado:

```bash
py -m pip_audit -r requirements.txt
```

**Resultado obtido:**

`No known vulnerabilities found`

Isso significa que não foram encontradas vulnerabilidades conhecidas nas dependências declaradas no projeto durante a verificação.

## 5. Melhorias realizadas na aplicação

Durante a revisão do projeto, foram realizadas melhorias na entrada de senhas e no gerenciamento das conexões com o banco de dados.

### 5.1. Proteção da senha durante a digitação

Anteriormente, a senha digitada pelo usuário aparecia no terminal.

Foi implementada a função `getpass()`, que oculta os caracteres durante a digitação da senha, tanto no cadastro quanto no login.

### 5.2. Confirmação de senha no cadastro

Foi adicionada uma segunda solicitação de senha durante o cadastro.

O sistema compara as duas informações e somente permite continuar quando elas são iguais.

Caso sejam diferentes, o cadastro é interrompido e uma mensagem informa que as senhas não coincidem.

### 5.3. Remoção da consulta de hash pelo menu

Foi removida do menu principal a opção que permitia consultar o hash armazenado no banco de dados.

Essa alteração reduz a exposição desnecessária de informações relacionadas à autenticação pela interface do programa.

### 5.4. Gerenciamento das conexões SQLite

Foi utilizado o recurso `closing()` para garantir o fechamento das conexões com o banco de dados após as operações.

Essa melhoria contribui para o gerenciamento adequado dos recursos utilizados pela aplicação.

## 6. Relação com OWASP e boas práticas de segurança

As melhorias realizadas estão relacionadas a recomendações de segurança presentes no OWASP Top 10 e em boas práticas de proteção de credenciais.

- **A02 — Cryptographic Failures:** relacionada à proteção de informações sensíveis, como senhas e hashes de autenticação.
- **A07 — Identification and Authentication Failures:** relacionada aos mecanismos de identificação e autenticação dos usuários.

A aplicação utiliza Argon2id para armazenar hashes das senhas, evitando guardar as senhas originais em texto puro.

Também utiliza consultas parametrizadas no SQLite, reduzindo o risco de injeção de SQL.

Essas referências foram utilizadas como orientação para avaliar e melhorar a segurança da aplicação. Não representam vulnerabilidades confirmadas nessas categorias.

## 7. Testes realizados após as melhorias

Após as alterações, foram realizados testes para verificar o funcionamento da aplicação:

- Cadastro de usuário com senha e confirmação.
- Tentativa de cadastro com senhas diferentes.
- Login utilizando as credenciais cadastradas.
- Análise estática do código com Bandit.
- Verificação das dependências com pip-audit.

Os resultados das ferramentas foram registrados na pasta `evidencias`.

## 8. Conclusão

A auditoria permitiu revisar a segurança da aplicação de autenticação e implementar melhorias na proteção das credenciais e no gerenciamento das conexões com o banco de dados.

O Bandit não identificou problemas nos arquivos analisados e o pip-audit não encontrou vulnerabilidades conhecidas nas dependências declaradas.

Com as melhorias realizadas e os testes executados, o projeto apresenta práticas de segurança mais adequadas para o seu contexto acadêmico.

É importante destacar que os resultados das ferramentas não garantem a ausência de todas as vulnerabilidades, mas representam uma etapa importante na avaliação e melhoria da segurança da aplicação.

## 9. Evidências

As evidências da auditoria estão armazenadas na pasta `evidencias`, contendo:

- `bandit.txt` — resultado da análise estática do código.
- `pip_audit.txt` — resultado da verificação das dependências.

## Classificação dos achados segundo OWASP e ISO/IEC 27002:2022

As melhorias identificadas durante a revisão manual da aplicação foram relacionadas a referências reconhecidas de segurança da informação.

### Achado 1 — Exibição da senha durante a digitação

- **Problema identificado:** durante o cadastro e o login, a senha poderia aparecer visivelmente no terminal.
- **Correção realizada:** utilização da função `getpass()` do Python, que oculta os caracteres digitados.
- **OWASP:** A07 — Identification and Authentication Failures (Falhas de Identificação e Autenticação), por estar relacionado à proteção do processo de autenticação.
- **ISO/IEC 27002:2022:** Controle 8.5 — Secure authentication (Autenticação segura), relacionado à implementação de mecanismos seguros de autenticação.

### Achado 2 — Consulta do hash pelo menu principal

- **Problema identificado:** a aplicação disponibilizava uma opção no menu principal para consultar o hash de senha de um usuário, expondo uma informação interna de autenticação pela interface.
- **Correção realizada:** remoção da opção de consulta de hash do menu principal, mantendo a consulta fora das funcionalidades oferecidas ao usuário.
- **OWASP:** A02 — Cryptographic Failures (Falhas Criptográficas), relacionada à proteção de informações sensíveis.
- **ISO/IEC 27002:2022:** Controle 5.17 — Authentication Information (Informações de Autenticação), relacionado à proteção das informações utilizadas na autenticação.

### Considerações

A classificação foi realizada com base na relação entre as melhorias implementadas e as boas práticas descritas pelo OWASP e pela ISO/IEC 27002:2022.

Essas referências foram utilizadas como orientação para a revisão e melhoria da aplicação. Isso não significa que o sistema possua certificação ou conformidade formal com esses padrões.

## Revisão do gerenciamento de segredos

Foi realizada uma revisão manual dos arquivos `main.py`, `autenticacao.py` e `requirements.txt`, com o objetivo de verificar a presença de informações confidenciais diretamente no código-fonte.

Durante a análise, não foram identificadas senhas fixas, chaves privadas, tokens de acesso ou chaves de API nos arquivos examinados.

Também foram verificadas as seguintes práticas:

- As senhas são recebidas durante a execução do programa utilizando `getpass()`, evitando sua exibição no terminal.
- As senhas são protegidas pelo algoritmo Argon2id antes de serem armazenadas.
- O banco de dados SQLite armazena os hashes das senhas, e não as senhas originais.
- O arquivo `requirements.txt` declara a dependência `argon2-cffi`, sem conter credenciais ou informações confidenciais.

**Resultado:** não foram identificados segredos ou credenciais fixas nos três arquivos analisados. A aplicação utiliza mecanismos de proteção para o recebimento e armazenamento das senhas.

## Evidências das correções realizadas

Foram registradas capturas de tela das versões anterior e atualizada da aplicação, demonstrando as alterações realizadas durante a auditoria.

### Correção 1 — Ocultação de senhas

- **Evidência 01:** demonstra o comportamento anterior, no qual as senhas eram digitadas utilizando `input()`.
- **Evidência 02:** demonstra o comportamento atualizado, utilizando `getpass()` para ocultar as senhas durante a digitação e solicitar sua confirmação no cadastro.

### Correção 2 — Remoção da consulta de hash pelo menu

- **Evidência 03:** apresenta a versão anterior, que disponibilizava a opção de consultar o hash armazenado.
- **Evidência 04:** apresenta a versão atualizada, na qual essa opção não está mais disponível no menu principal.

As capturas permitem comparar visualmente os comportamentos anterior e atualizado da aplicação e documentar as melhorias implementadas.