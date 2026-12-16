# Jasmine - WannaCry 💻 🔒

---

## ⚠️ Aviso Importante!

### Vírus do tipo ransomware criado para fins educativos e estudos sobre cibersegurança; caso alguém altere o código ou use-o para fins lucrativos e maliciosos, o criador (eu) não se responsabiliza por qualquer ação feita por um usuário mal-intencionado; apenas estou divulgando o código para mais pessoas verem e estudarem sobre pentest, escrita de malware e análise de malware.

---

## 📃 Sobre o ransomware

### Este ransomware foi criado como uma forma de prática do curso de CyberSegurança da DIO. Entretanto, apesar de ser bem simples e básico, já dá pra entender a lógica e ter uma base para entender como outros vírus foram projetados; apesar de básico, já é capaz de criar uma chave para criptografia aleatória e criptografar todos os arquivos de uma pasta a partir dessa chave.

---

## ⚙️ Como o Jasmine funciona

### O Jasmine funciona da seguinte forma: existem vários blocos de código que só funcionam após serem chamados, as famosas funções ou métodos. Contudo, cada método tem seu papel nesse programa que se separa em alguns métodos:

### 🔑 Primeiro método

O primeiro método tem a função de usar a biblioteca cryptography.fernet do Python para gerar uma chave aleatória de criptografia para no futuro usarmos essa chave para criptografar os arquivos de uma pasta.

### 📝 Segundo método

O segundo método gera um arquivo chamado "chave.key" onde no programa ele  escreve aquela chave que a gente gerou no método anterior neste arquivo "chave.key"

### 🔐 Terceiro método

Este terceiro método basicamente vai ler o arquivo que você quer criptografar, e guardar o que tem dentro do arquivo em uma variável chamada "dados". Após isso irá ser criada uma variável chamada de "dados_criptografados" que, como o nome já diz, vai tomar conta de guardar os dados criptografados; ou seja, eu irei ler o que tem dentro dos arquivos, depois criptografar e salvar esses dados criptografados dentro de uma variável chamada "dados_criptografados". 

Após salvar os dados criptografados dentro da variavel "dados_criptografados", irei abrir o arquivo que quero criptografar, ler oque tem dentro dele e dar o apelido para ele de "file" assim quando eu digitar "file.write()" por exemplo poderei escrever algo dentro do arquivo, e usar a função ".write()" do python que serve puramente para escrever algo dentro do arquivo, e para indicar oque quero escrever dentro do arquivo preciso colocar oque quero escrever dentro do "()" da função ".write()". Entretanto como quero criptografar o arquivo, irei sobreescrever este arquivo e colocar dentro dele no caso substituir oque ta dentro dele pelos dados criptografados, na pratica para fazer isso com o write ficaria: "file.write(dados_criptografados)". 

### 🔎 Quarto metodo

O quarto metodo servirá para encontrar os arquivos presentes dentro de uma certa pasta, percorrer todos esses arquivos e logo após colocar todos eles dentro de uma lista ou array de arquivos chamada "lista" onde irei percorrer essa lista buscando também verificar se o arquivo principal "Jasmine.py" não entra nessa lista, e se não  tem nenhum arquivo terminado em ".key" porque se o virus criptografar ele mesmo ou criptografar o arquivo contendo a chave, fica impossivel recuperar os dados.

### 💬 Quinto metodo

O quinto método não é tão importante, mas serve para simular a mensagem de resgate para causar terror na vítima e pressioná-la a pagar o valor para ter seus arquivos de volta.

### 🌐 Sexto método

O sexto método será o método que irá chamar todos os outros métodos, criar variáveis para percorrer a lista de arquivos e que vai chamar o método de criptografia para criptografar cada arquivo que encontrar.

---

## 🔎 O if no final

O if no final serve basicamente para que, caso o usuário execute diretamente o código com python ./Jasmine.py, esse if chame o método main que desencadeia todas as outras ações.

---

## 🤔 Como rodar em minha máquina?

### É bem fácil e qualquer um consegue; basta clonar este repositório ou fazer download dele; logo após, entre na pasta onde ele está, no caso, por exemplo:

```bash
cd /home/seuNome/Downloads/Jasmine
```

### E logo após entrar na terminal do seu computador ou na cmd se estiver no windows, após entrar rode o comando: "python ./Jasmine.py" e pronto, você vai notar uma mensagem que apareceu no terminal que é o primeiro verso da musica "never gonna give" de Rick Astley, caso apareça deu tudo certo e basta entrar no vs code na pasta do projeto Jasmine e vai notar que temos os arquivos "chave.key" e "LEIA-ME AGORA.txt" que foram gerados, além disso vai notar que os arquivos "minhasSenhas", "pessoasQueOdeio" e "pesoasQueGostoSemElasSaberem" dentro da pasta "test_files" vai estar lotado de caracteres sem sentido.

---

### 🎉 Thank you so much por ter lido essa documentação. A conclusão é que você deve ficar atento no que baixa e oque roda na internet e é isso...

**Nos vemos no próximo deploy....**
