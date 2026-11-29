let valores = [];

const addValor = (x) => {
    valores.push([valores.length + 1, x]);
};

const media = () => {
    let soma = 0;
    for (const x of valores) {
        soma += x[1];
    }
    return soma / valores.length;
};

const drawBasic = () => {
    const data = new google.visualization.DataTable();
    data.addColumn('number', 'Pos');
    data.addColumn('number', 'X');
    data.addRows(valores);
    const options = { hAxis: { title: 'Posição' }, vAxis: { title: 'Valor de X' } };
    const chart = new google.visualization.LineChart(document.getElementById('chart_div'));
    chart.draw(data, options);
};
