<!DOCTYPE html>
<html lang="pt-BR">

<head>
    <meta charset="utf-8">
    <title>Clientes</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet"
        integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">
</head>

<body class="bg-light">
    <?php

    require_once 'conectaBD.php';

    // Credenciais vêm do ambiente; assim senhas não são publicadas no Git.
    $banco = new ConexaoBD(
        getenv('DB_HOST') ?: 'localhost',
        getenv('DB_PORT') ?: '5432',
        getenv('DB_NAME') ?: 'postgres',
        getenv('DB_USER') ?: 'postgres',
        getenv('DB_PASSWORD') ?: ''
    );

    $conexaoStatus = $banco->conectar();
    if ($conexaoStatus) {
        $classeStatus = 'alert alert-success';
        $mensagemStatus = 'Conexão realizada com sucesso!';

        $pdo = $banco->getConexao();

        $textoQuery = "SELECT id_cliente, nome_cliente, cpf_cliente, 
                    email_cliente,data_nascimento_cliente FROM cliente";
        $resultSet = $pdo->query($textoQuery);

        $clientes = $resultSet->fetchAll(PDO::FETCH_ASSOC);

        $banco->desconectar();
    } else {
        $classeStatus = 'alert alert-danger';
        $mensagemStatus = 'Falha na conexão: ' . $banco->getUltimoErro();
    }

    ?>
    <div class="container py-5">
        <div id="statusConexao" class="<?= $classeStatus ?>" role="alert">
            <?= htmlspecialchars($mensagemStatus) ?>
        </div>
        <?php if ($conexaoStatus): ?>
            <h1>Lista de Clientes</h1>
            <div class="table-responsive">
                <table class="table table-striped table-hover table-bordered">
                    <thead class="table-dark">
                        <tr>
                            <th>Id do Cliente</th>
                            <th>Nome do Cliente</th>
                            <th>CPF do cliente</th>
                            <th>Email</th>
                            <th>Data de Nascimento</th>
                        </tr>
                    </thead>

                    <tbody>
                        <?php foreach ($clientes as $cliente): ?>
                            <tr>
                                <!-- Toda informação vinda do banco é escapada antes de virar HTML. -->
                                <td><?= htmlspecialchars((string) $cliente['id_cliente']) ?></td>
                                <td><?= htmlspecialchars($cliente['nome_cliente']) ?></td>
                                <td><?= htmlspecialchars(preg_replace("/(\d{3})(\d{3})(\d{3})(\d{2})/", "$1.$2.$3-$4", $cliente['cpf_cliente'])) ?>
                                </td>
                                <td><?= htmlspecialchars($cliente['email_cliente']) ?></td>
                                <td><?= htmlspecialchars(date('d/m/Y', strtotime($cliente['data_nascimento_cliente']))) ?></td>
                            </tr>
                        <?php endforeach; ?>
                    </tbody>
                </table>
            </div>
    <?php endif; ?>
    </div>

</body>

</html>
