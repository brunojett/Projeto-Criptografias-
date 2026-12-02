# Entrega 3 — Varredura de Portas e Serviços

## 1. Objetivo

Realizar uma varredura de portas e serviços utilizando o Nmap, identificando possíveis pontos de exposição em um ambiente local e avaliando a necessidade de medidas de segurança.

## 2. Ambiente utilizado

- Sistema operacional: Windows 11
- Ferramenta: Nmap 7.993
- Alvo da varredura: `127.0.0.1` (computador local)
- Terminal: PowerShell

## 3. Ferramenta utilizada

O Nmap é uma ferramenta de segurança utilizada para identificar portas abertas, serviços e informações sobre dispositivos em uma rede.

Nesta atividade, foi utilizado para analisar as portas TCP do próprio computador.

## 4. Comando executado

```powershell
nmap -sV 127.0.0.1
```

O parâmetro `-sV` permite tentar identificar as versões e os serviços associados às portas encontradas.

Para salvar o resultado em arquivo:

```powershell
nmap -sV 127.0.0.1 -oN ".\evidencias\varredura_nmap.txt"
```

## 5. Evidências

Os resultados da atividade estão armazenados na pasta `evidencias`:

- `varredura_nmap.txt`: resultado da varredura realizada.
- `captura_varredura.png`: captura de tela do resultado.

## 6. Execução

Para reproduzir a atividade:

1. Instalar o Nmap no Windows.
2. Abrir o PowerShell.
3. Acessar a pasta do projeto.
4. Executar o comando de varredura apresentado anteriormente.
5. Consultar os resultados gerados.

## 7. Considerações finais

A atividade permitiu conhecer o funcionamento do Nmap e identificar portas e serviços disponíveis no computador local. Os resultados foram utilizados para analisar possíveis exposições e propor recomendações de segurança.