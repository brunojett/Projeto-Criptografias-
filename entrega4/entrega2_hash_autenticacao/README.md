# Projeto Integrador — Hash, Autenticação e Auditoria de Segurança

## Entrega 2 — Hash e autenticação segura

### 1. Problema e objetivo

A aplicação demonstra como cadastrar usuários e autenticar acessos sem armazenar senhas em texto puro. O objetivo é proteger as credenciais caso o banco de dados seja acessado indevidamente.

### 2. Ambiente e tecnologias

- Python 3
- SQLite, para armazenar os usuários
- Biblioteca `argon2-cffi`
- Algoritmo Argon2id

### 3. Algoritmo e justificativa

Foi escolhido o Argon2id, uma função de derivação de chave projetada para armazenamento de senhas. Ela possui custo configurável de memória e processamento, tornando mais caras as tentativas em massa de adivinhar senhas.

A biblioteca `argon2-cffi` gera automaticamente um salt aleatório e inclui no texto codificado do hash as informações necessárias para a verificação.

SHA-256 isolado não é indicado para armazenamento de senhas porque é uma função hash geral muito rápida. Para senhas, deve-se preferir uma função própria para derivação de senhas, como Argon2id.

### 4. Implementação e execução

#### Instalar dependências

```powershell
py -m pip install -r requirements.txt
```

#### Iniciar a aplicação

```powershell
py main.py
```

#### Funcionalidades

1. **Cadastrar usuário:** solicita nome de usuário, senha e confirmação da senha. As duas senhas precisam ser iguais para concluir o cadastro.
2. **Fazer login:** busca o hash armazenado e utiliza `PasswordHasher.verify()` para verificar a senha.
3. **Proteção da digitação:** utiliza `getpass()` para ocultar a senha durante o cadastro e o login.

O banco de dados é criado automaticamente em `dados/usuarios.db`.

### 5. Testes e evidências

Foram considerados os seguintes testes:

1. Cadastro de usuário.
2. Tentativa de cadastro com senhas diferentes.
3. Cadastro com senhas iguais.
4. Login com a senha correta.
5. Login com senha incorreta.

### 6. Riscos, limitações e melhorias

- Este projeto é didático e não deve ser colocado em produção sem controles adicionais.
- Em uma aplicação real, também são necessários transporte HTTPS, limitação de tentativas, recuperação segura de conta, política de senhas e proteção do banco de dados.
- O exemplo não implementa sessões, tokens ou recuperação de senha.
- O banco SQLite e os dados são locais à máquina.
- As senhas de demonstração devem ser fictícias.

### 7. Referências

- Documentação oficial do argon2-cffi: https://argon2-cffi.readthedocs.io/
- RFC 9106 — Argon2 Memory-Hard Function: https://www.rfc-editor.org/rfc/rfc9106