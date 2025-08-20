1. **Conhece os princípios SOLID?**  
   - Sim, os conheço os principios e ja os utilizei durante meus projetos academicos. Como principal exemplo tenho a bibliopedia uma plataforma no estilo do IMDB voltado a avaliação e compras de livros, foi necessario esse olhar por conta das diversas funcionalidades, objetos e APIs que foram utilizadas 
   ````
        S – Princípio da Responsabilidade Única (Single Responsibility Principle)
        Uma classe ou módulo deve focar em uma única tarefa bem definida.
        Exemplo: Numa API de Vendas feita com Spring Boot, separei as classes para cuidar do registro de produtos, do fluxo de pedidos e da gestão de usuários. Cada classe cuidava só de uma coisa, evitando ligações desnecessárias.

        O – Aberto/Fechado (Open/Closed Principle)
        O código deve aceitar novas funcionalidades, sem precisar ser alterado.
        Exemplo: No Bibliopedia, usei interfaces e abstrações no código Python para encaixar diferentes APIs (Google Books e outras que poderiam surgir) sem mudar a base do programa.

        L – Princípio da Substituição de Liskov (Liskov Substitution Principle)
        As classes filhas devem funcionar no lugar das classes pais sem causar problemas.
        Exemplo: No App de Gastos em Kotlin, usei a herança para criar tipos de itens (por unidade, por peso). Todos vinham de uma classe abstrata "Item", permitindo tratá-los da mesma forma na lista de compras.

        I – Segregação de Interfaces (Interface Segregation Principle)
        É melhor ter várias interfaces específicas do que uma única interface gigante.
        Exemplo: Na API de Vendas, com Spring Data JPA, criei repositórios só para Produto e Pedido, ao invés de um repositório único misturando tudo. O código ficou mais organizado e fácil de arruma-lo caso necessario.

        D – Inversão de Dependência (Dependency Inversion Principle)
        É melhor depender de abstrações do que de implementações diretas.
        Exemplo: Na API de Vendas, usei a injeção de dependências do Spring (@Autowired) para soltar os controladores das classes de serviço. Os controladores não dependiam da implementação em si, mas sim da interface/abstração.
   ````

2. **Conhece protocolos de comunicação além do HTTP?**  
   - SMTP – tive contato tanto em estudos quanto na prática. No curso de PHP, utilizei o PHPMailer para envio de e-mails via SMTP. Além disso, no projeto Bibliopedia, desenvolvi um sistema de confirmação de e-mail utilizando a biblioteca smtplib em Python, garantindo a comunicação entre o sistema e os usuários.

   - WebSockets – Ainda não usei em um projeto real, mas conheço o funcionamento e aplicação em sistemas que exigem comunicação em tempo real como chats.


3. **Conhece dispositivos IoT?**  
   - Tive contato com arduinos, sensores e motores durante o curso de Robótica, onde aprendi o básico de programação embarcada e conceitos de automação.

4. **Pretende usar ou usou IA para alguma parte deste teste?**  
   - Foi utilizado **ChatGPT** como corretor da documentação e para geração e correção de algumas exceções(como comentado no código).


