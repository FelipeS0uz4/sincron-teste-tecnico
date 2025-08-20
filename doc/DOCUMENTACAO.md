# Por que o servidor foi desenvolvido dessa forma?
Este servidor foi desenvolvido para simular o fluxo real de gestão de leitos hospitalares e pacientes.
O objetivo é fornecer uma API simples, porém funcional e extensível, que permita:

- Cadastrar pacientes e leitos.

- Atribuir pacientes a leitos.

- Transferir pacientes entre leitos (liberando automaticamente o leito anterior).

- Monitorar em tempo real o status dos leitos e pacientes.

# O que passou pela sua cabeça durante o desenvolvimento (raciocínio);
Quando comecei a desenvolver o servidor, pensei primeiro em simplicidade e usabilidade no ambito da empresa e como ela trabalha em soluções hospitalares, então imaginei que a aplicação precisaria ser clara, confiável e fácil de entender por qualquer desenvolvedor que fosse dar manutenção. Por isso escolhi o Flask, que é direto ao ponto, sem burocracia de configuração.

Na parte do banco de dados, optei inicialmente pelo SQLite porque queria algo que funcionasse imediatamente em qualquer máquina, sem depender de instalar MySQL ou Postgres. Isso deixou o protótipo rápido de testar, mas já planejei que em produção seria necessário usar algo mais robusto (como MySQL, que também já considerei no design via SQLAlchemy).

Na modelagem pensei em duas entidades principais: Paciente e Leito. Minha primeira dúvida foi: coloco o histórico de movimentações agora ou deixo simples? Decidi deixar simples, focando em apenas registrar o leito atual do paciente e o status do leito. Minha lógica foi: “primeiro resolver o fluxo básico de cadastrar, atribuir e liberar, depois evoluir”.

## Principais decisões técnicas e trade-offs;
### Decisões Técnicas:
- O Flask e SQLAlchemy são simples, leve e rápido de prototipar.
- Desenvolvimento inicial usando SQLite por ser simples e não exigir setup de servidor.
- Usar SQLAlchemy para abstrair queries e relacionamentos, deixando código mais simples e limpo.

### Trade-Offs:
- Uso frameworks mais robustos (ex.: Django ou NestJS).
- O SQLAlchemy tem menor performance em cenários de altíssima carga comparado ao SQL puro então é algo a se mudar em projetos grandes.
- Poderia ser colocado futuramente algo voltado ao historico de trasferencias do paciente .


## Justificativa das bibliotecas
- Flask → Framework web simples e rápido para construir APIs, além de já ter familiaridade com ele.
- SQLAlchemy → ORM que abstrai consultas SQL, deixando o código mais limpo e já utilizado em projetos anteriores.

# COMO EXECUTAR ?
Primeiro, faça o clone do repositório:
````
 git clone https://github.com/FelipeS0uz4/sincron-teste-tecnico.git
````
No terminal, instale as dependências:
````
pip install -r requirements.txt
````
Por fim, execute o servidor no arquivo "app.py".

Indico o uso de uma plataforma para testar APIs, como o Postman (inclusive utilizado nas imagens de exemplo).


## CADASTRAR LEITO 
Para utilizar tal função será necessario utilizar o metodo POST e colocando o link correspondente:
````
http://127.0.0.1:5000/leito
````
com isso deverá ir na janela "Body" e certificar que será Json e no formato abaixo:
````
{
    "numero": "Numero do leito que será registrado"
}
````

Imagem demonstrativa:

<img width="606" height="647" alt="image" src="https://github.com/user-attachments/assets/6e5603c6-a1d4-45ae-a5f7-ca6d00740559" />

## CADASTRAR PACIENTE 
Para utilizar tal função será necessario utilizar o metodo POST e colocando o link correspondente:
````
http://127.0.0.1:5000/paciente
````
com isso deverá ir na janela "Body" e certificar que será Json e no formato abaixo:
````
{
    "nome": "Nome do Paciente", 
    "condicao": "Condição que se encontra por exemplo: Pós-operatório e etc.."
}
````

Imagem demonstrativa:

<img width="566" height="687" alt="image" src="https://github.com/user-attachments/assets/86e36a00-2c76-4720-b7aa-ae0c55aa596a" />

## VINCULAR PACIENTE E SEU LEITO
Para utilizar tal função será necessario utilizar o metodo PUT e colocando o link correspondente:
````
http://127.0.0.1:5000/(id do paciente)/(id do leito)
````
Isso lhe retornará um JSON com as seguintes informações:
````
{
    "mensagem": "{Nome do paciente} foi atribuído ao leito {Numero do leito}"
}
````

caso ja esteja em uso o leito lhe voltara:
````
{
    "erro": "Leito em uso"
}
````
## LIBERAR LEITO
Para utilizar tal função será necessario utilizar o metodo PUT e colocando o link correspondente:
````
    http://127.0.0.1:5000/liberar/(idleito)
````
Imagem demonstrativa:

<img width="526" height="535" alt="image" src="https://github.com/user-attachments/assets/aacf9167-ceb0-4902-9606-ede9eaacabc8" />

## VER TODOS PACIENTES CADASTRADOS E SEUS LEITOS
Para utilizar tal função será necessario utilizar o metodo GET e colocando o link correspondente:
````
    http://127.0.0.1:5000/status/paciente
````
Isso lhe retornará um JSON com as seguintes informações de cada paciente:

````
    {
        "condicao": "Pós-operatório",
        "id": "O id do paciente na qual ele foi registrado",
        "leito": "Leito que se encontra",
        "nome": "Nome do Paciente",
        "prioridade": "E a prioridade do caso do mesmo"
    }
````

Imagem demonstrativa:

<img width="526" height="828" alt="image" src="https://github.com/user-attachments/assets/f8caf92c-bc87-4e1c-a8ea-ca07854761f5" />

## VER TODOS LEITOS (OCUPADOS,LIVRES E MANUTENÇÂO)

Para utilizar tal função será necessario utilizar o metodo GET e colocando o link correspondente:
````
    http://127.0.0.1:5000/status/leito
````
Isso lhe retornará um JSON com as seguintes informações de cada leito:

````
    {
        "numero": "Numero do Leito",
        "paciente": "Nome do paciente a utilizando ou null caso esteja livre",
        "status": "Se o leito esta OCUPADO,LIVRE E MANUTENÇÂO"
    }
````
Imagem demonstrativa:

<img width="551" height="828" alt="image" src="https://github.com/user-attachments/assets/03188d70-c111-4507-a659-2bc350255a5b" />
