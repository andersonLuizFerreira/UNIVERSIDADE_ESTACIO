// A fórmula do IMC divide o peso (kg) pelo quadrado da altura (m).
const imc = (peso, altura) => peso / (altura * altura);
const situacao = (valor_imc) => {
    if(valor_imc < 18.5) return "Abaixo do peso";
    else if (valor_imc < 25) return "Peso Ideal, Parabéns!!!";
    else if (valor_imc < 30) return "Levemente acima do peso";
    else if (valor_imc < 35) return "Obesidade grau I";
    else if (valor_imc < 40) return "Obesidade grau II (severa)";
    else return "Obesidade grau III (obesidade mórbida)";
};
