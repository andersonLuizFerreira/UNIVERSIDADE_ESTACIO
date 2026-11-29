<!DOCTYPE html>
<html lang="pt-BR">
    <head>
        <meta charset="utf-8">
        <title>Arrays em PHP</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">
    </head>
    <body class="bg-light">
       <?php
            //Declarando array multidimensional em PHP
            $alunos = array(
                array("João", 8.7 , 9.1),
                array("Maria", 9.2 , 8.9),
                array("Fernanda", 8.7, 9.1)
            );

            // A função isola a regra de cálculo e pode ser reutilizada.
            function calcula_media (float $n1, float $n2): float {
                return ($n1 + $n2)/2;
            }
       ?>
       <div class="container py-5">
            <h1>Arrays multidimensionais com PHP</h1>
            <div class="table-responsive">
                <table class="table table-striped table-hover table-bordered">
                    <thead class="table-dark">
                        <tr>
                            <th>Aluno</th>
                            <th>Nota P1</th>
                            <th>Nota P2</th>
                            <th>Média do Aluno</th>
                        </tr>
                    </thead>

                    <tbody>
                        <?php foreach ($alunos as $aluno): ?>
                            <tr>
                                <td><?= htmlspecialchars($aluno[0]) ?></td>
                                <td><?= number_format($aluno[1],2, ',', '.') ?></td>
                                <td><?= number_format($aluno[2],2, ',', '.') ?></td>
                                <td><?= number_format(calcula_media($aluno[1],$aluno[2]), 2,',','.') ?></td>
                            </tr>
                        <?php endforeach; ?>
                    </tbody>
                </table>
            </div>
       </div>

    </body>
</html>
