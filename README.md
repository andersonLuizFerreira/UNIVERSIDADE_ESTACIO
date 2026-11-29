# Exercícios — Universidade Estácio

Este repositório reúne exercícios didáticos de C, Python, HTML/CSS/JavaScript,
PHP e SQL. Cada pasta representa uma etapa de estudo; por isso, os exemplos
priorizam código legível e comentários que expliquem os conceitos praticados.

## Como validar os exemplos

- **C:** compile com `gcc -std=c11 -Wall -Wextra arquivo.c -o programa`.
- **Python:** execute com `python arquivo.py`.
- **JavaScript:** use `node --check arquivo.js` para validar a sintaxe; os
  exemplos visuais devem ser abertos pelo respectivo `main.html`.
- **PHP:** valide com `php -l arquivo.php` e execute em um servidor PHP local.
- **SQL:** os scripts usam sintaxe do PostgreSQL e devem ser executados na
  ordem indicada pelos nomes e dependências das tabelas.

> Nunca grave senhas no repositório. Os exemplos PHP leem a configuração do
> banco pelas variáveis `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` e
> `DB_PASSWORD`.

