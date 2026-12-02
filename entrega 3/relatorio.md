## 1. Problema e objetivo

A atividade tem como objetivo identificar portas e serviços disponíveis em um ambiente local, avaliar possíveis pontos de exposição e propor medidas para melhorar a segurança.

## 2. Ambiente e tecnologias

- Sistema operacional: Windows 11.
- Ferramenta de varredura: Nmap 7.993.
- Terminal utilizado: PowerShell.
- Alvo analisado: 127.0.0.1 (localhost).

## 3. Autorização e escopo

O teste foi realizado no próprio computador, utilizando o endereço 127.0.0.1, que representa a máquina local.

A atividade foi executada com autorização, sem realizar varreduras em redes ou dispositivos de terceiros.

O escopo foi limitado à identificação de portas TCP e serviços disponíveis no computador analisado.

## Análise dos resultados da varredura

A varredura foi realizada utilizando o Nmap no endereço `127.0.0.1`, que representa o próprio computador.

O comando utilizado foi:

```bash
nmap -sV 127.0.0.1
```

Na varredura registrada como evidência principal, foram identificadas **5 portas TCP abertas e 995 portas fechadas**, entre as 1000 portas verificadas pelo Nmap.

### Tabela de portas identificadas

| Porta | Protocolo | Serviço identificado pelo Nmap | Análise |
|---|---|---|---|
| 135 | TCP | MSRPC | Serviço de comunicação do Windows. |
| 445 | TCP | microsoft-ds? | Possivelmente relacionado ao compartilhamento de arquivos SMB. |
| 6666 | TCP | irc? | Serviço não identificado com certeza. |
| 8080 | TCP | http-proxy? | Possível serviço HTTP ou proxy, sem confirmação. |
| 10000 | TCP | snet-sensor-mgmt? | Serviço não identificado com certeza. |

### Avaliação de riscos

A existência de portas abertas representa possíveis pontos de exposição do computador. Entretanto, uma porta aberta não significa necessariamente uma vulnerabilidade.

As portas 135 e 445 merecem atenção por estarem relacionadas a serviços do Windows e ao compartilhamento de arquivos. As portas 6666, 8080 e 10000 precisam de identificação mais precisa antes de qualquer conclusão sobre sua necessidade ou segurança.

### Recomendações

- Manter ativos apenas os serviços necessários.
- Restringir o acesso às portas por meio do Firewall do Windows.
- Evitar expor serviços de compartilhamento e administração para redes não confiáveis.
- Investigar serviços cuja identificação não foi confirmada.
- Realizar novas verificações após eventuais alterações de configuração.

### Conclusão

A atividade permitiu identificar portas TCP abertas no computador local utilizando o Nmap. Os resultados demonstram a importância de conhecer os serviços disponíveis e avaliar sua necessidade, contribuindo para a redução da superfície de ataque.

Porta	Risco potencial	Recomendação
135	Exposição de serviços RPC.	Restringir pelo Firewall do Windows.
445	Possível exposição de compartilhamento SMB.	Desabilitar compartilhamento desnecessário e restringir acesso.
6666	Serviço não identificado.	Identificar a aplicação responsável e restringir acesso.
8080	Possível serviço HTTP ou proxy.	Verificar a aplicação e limitar o acesso.
10000	Serviço não identificado.	Identificar o serviço e avaliar sua necessidade.

## 5. Metodologia e execução

A varredura foi realizada utilizando o Nmap no endereço `127.0.0.1`, que representa o próprio computador.

O comando utilizado foi:

```bash
nmap -sV 127.0.0.1
```

A opção `-sV` permite identificar os serviços e suas versões, quando possível.

Para salvar o resultado em arquivo, foi utilizado:

```bash
nmap -sV 127.0.0.1 -oN ".\evidencias\varredura_nmap.txt"
```

## 6. Testes e evidências

A varredura identificou cinco portas TCP abertas e 995 portas fechadas, considerando as mil portas analisadas pelo Nmap.

As evidências foram armazenadas na pasta `evidencias`:

- `varredura_nmap.txt`: resultado da varredura.
- `captura_varredura.png`: captura de tela da execução.

## 7. Limitações e melhorias

A análise foi limitada ao próprio computador e às portas TCP verificadas pelo Nmap em sua configuração padrão.

A identificação de alguns serviços não foi conclusiva. Também não foi realizado um teste de conexão SSH.

Como melhorias, recomenda-se identificar os serviços desconhecidos, revisar as regras do Firewall do Windows, manter o sistema atualizado e realizar novas verificações periodicamente.

## 8. Conclusão

A atividade permitiu conhecer o funcionamento do Nmap e identificar portas e serviços disponíveis no computador local.

Os resultados demonstraram a importância de analisar os serviços em execução, verificar a necessidade de cada porta aberta e aplicar medidas para reduzir possíveis exposições.

A varredura não comprovou a existência de vulnerabilidades, mas permitiu identificar pontos que merecem atenção e acompanhamento.

## 9. Referências

NMAP PROJECT. **Nmap Reference Guide**. Disponível em: https://nmap.org/book/man.html. Acesso em: 2 dez. 2026.