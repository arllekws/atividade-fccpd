# Desafio de Microsserviços com Docker

Este projeto implementa um sistema de microsserviços simples usando Docker e Docker Compose.

## Estrutura

- `users_service`: Microsserviço para gerenciar usuários.
- `orders_service`: Microsserviço para gerenciar pedidos, que consome dados do `users_service`.
- `gateway_service`: API Gateway que atua como ponto de entrada para os outros serviços.
- `docker-compose.yml`: Orquestra a execução dos contêineres.

## Como Executar

1. **Construir e iniciar os contêineres:**

   ```bash
   docker-compose up --build
   ```

2. **Testar os endpoints:**

   - **Listar todos os usuários:**
     ```bash
     curl http://localhost:8080/api/users
     ```

   - **Obter pedidos de um usuário específico (ex: usuário 1):**
     ```bash
     curl http://localhost:8080/api/orders/1
     ```
