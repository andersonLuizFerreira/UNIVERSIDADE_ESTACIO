<?php
// Parâmetros de conexão lidos do ambiente para não expor senhas no código.
define('HOST', getenv('DB_HOST') ?: 'localhost');
define('PORT', getenv('DB_PORT') ?: '5432');
define('DBNAME', getenv('DB_NAME') ?: 'postgres');
define('USER', getenv('DB_USER') ?: 'postgres');
define('PASSWORD', getenv('DB_PASSWORD') ?: '');

//try e catch para tratamento de exceção
try{

    //Estabelecimento a conexão com o banco:
    $dsn = new PDO(
        "pgsql:host=" . HOST . ";port=" . PORT . ";dbname=" . DBNAME,
        USER,
        PASSWORD,
        [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]
    );
        echo "Conexão aberta com sucesso!!!" . '<br>';
} catch (PDOException $e){
    echo 'A conexão falhou e retornou a seguinte mensagem de erro: ' .
    $e->getMessage();
}

//Encerramento da conexão
$dsn = null;
echo "Conexão encerrada";
?>
