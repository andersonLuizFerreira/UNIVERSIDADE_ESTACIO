<?php

/**
 * Classe responsável pela conexão com um banco de dados PostgreSQL.
 *
 * Os dados de acesso são recebidos pelo construtor e a conexão é
 * armazenada em um objeto da classe PDO.
 */
class ConexaoBD
{
    //---------------------------------------------------------------
    // Propriedades que armazenam os parâmetros de acesso ao banco

    // Endereço do servidor onde o PostgreSQL está instalado
    private string $HOST;

    // Porta utilizada pelo PostgreSQL
    private string $PORT;

    // Nome do banco de dados que será acessado
    private string $DBNAME;

    // Nome do usuário do banco de dados
    private string $USER;

    // Senha do usuário do banco de dados
    private string $PASSWORD;

    //---------------------------------------------------------------
    // Armazena o objeto PDO após a conexão ser estabelecida.
    // O tipo ?PDO indica que a propriedade aceita um objeto PDO ou null.
    private ?PDO $conexao = null;

    // Armazena a mensagem do último erro ocorrido durante a conexão.
    // Enquanto nenhum erro ocorrer, seu valor será null.
    private ?string $ultimoErro = null;

    /**
     * Método construtor da classe.
     *
     * É executado automaticamente quando um objeto ConexaoBD é criado.
     * Os parâmetros recebidos são guardados nas propriedades da classe.
     */
    public function __construct(
        string $host,
        string $port,
        string $dbname,
        string $user,
        string $password
    ) {
        // A palavra $this representa o objeto que está sendo criado.
        $this->HOST = $host;
        $this->PORT = $port;
        $this->DBNAME = $dbname;
        $this->USER = $user;
        $this->PASSWORD = $password;
    }

    /**
     * Tenta estabelecer a conexão com o banco de dados.
     *
     * @return bool Retorna true em caso de sucesso ou false em caso de erro.
     */
    public function conectar(): bool
    {
        // O try permite tentar a conexão e tratar uma possível exceção.
        try {
            //-------------------------------------------------------
            // Monta a DSN (Data Source Name) utilizada pelo PDO.
            // Ela informa o SGBD, servidor, porta e nome do banco.
            $dsn = sprintf(
                'pgsql:host=%s;port=%s;dbname=%s',
                $this->HOST,
                $this->PORT,
                $this->DBNAME
            );

            //-------------------------------------------------------
            // Cria a conexão, informando a DSN, o usuário, a senha
            // e as configurações que serão utilizadas pelo PDO.
            $this->conexao = new PDO(
                $dsn,
                $this->USER,
                $this->PASSWORD,
                [
                    // Faz o PDO lançar uma exceção quando houver um erro.
                    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,

                    // Retorna os registros como arrays associativos.
                    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC
                ]
            );

            // Limpa a mensagem de uma possível tentativa anterior.
            $this->ultimoErro = null;

            // Informa que a conexão foi estabelecida com sucesso.
            return true;
        } catch (PDOException $e) {
            //-------------------------------------------------------
            // O catch será executado se o PDO lançar uma exceção.

            // Garante que não exista uma conexão armazenada.
            $this->conexao = null;

            // Guarda a mensagem da exceção para consulta posterior.
            $this->ultimoErro = $e->getMessage();

            // Informa que não foi possível estabelecer a conexão.
            return false;
        }
    }

    /**
     * Encerra a conexão com o banco de dados.
     *
     * No PDO, atribuir null ao objeto libera a conexão.
     */
    public function desconectar(): void
    {
        $this->conexao = null;
    }

    /**
     * Disponibiliza o objeto PDO para a execução de comandos SQL.
     *
     * @return PDO|null Objeto da conexão ou null se não estiver conectado.
     */
    public function getConexao(): ?PDO
    {
        return $this->conexao;
    }

    /**
     * Disponibiliza a mensagem do último erro de conexão.
     *
     * @return string|null Mensagem do erro ou null se não houver erro.
     */
    public function getUltimoErro(): ?string
    {
        return $this->ultimoErro;
    }
}
