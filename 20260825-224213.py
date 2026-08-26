#!/usr/bin/<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Roulette Analyzer</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #0b1020;
    color: white;
    font-family: Arial, sans-serif;
}

.container {
    max-width: 700px;
    margin: auto;
    padding: 15px;
}

.card {
    background: #151d31;
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 15px;
}

h1 {
    text-align: center;
}

.grid {
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    gap: 7px;
}

button {
    border: none;
    border-radius: 9px;
    padding: 13px 5px;
    color: white;
    font-size: 16px;
    font-weight: bold;
}

.numero {
    background: #222c43;
}

.vermelho {
    background: #b91c2c;
}

.zero {
    background: #087f5b;
}

.sinal {
    background: #202a40;
    border-left: 5px solid #22c55e;
    border-radius: 10px;
    padding: 15px;
    margin: 10px 0;
}

.sinal.moderado {
    border-left-color: #f59e0b;
}

.sinal.fraco {
    border-left-color: #64748b;
}

.score {
    font-size: 25px;
    font-weight: bold;
}

.vizinhos {
    color: #60a5fa;
    font-weight: bold;
}

.historico {
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
}

.item {
    padding: 7px 10px;
    background: #26324d;
    border-radius: 20px;
}

.limpar {
    background: #7f1d1d;
    width: 100%;
}
</style>
</head>

<body>

<div class="container">

<div class="card">
<h1>🎯 Roulette Analyzer</h1>
<p style="text-align:center">
Análise estatística — Foco + 3 vizinhos
</p>
</div>

<div class="card">

<h2>🎲 Registrar resultado</h2>

<div id="numeros" class="grid"></div>

</div>

<div class="card">

<h2>📊 Últimos giros</h2>

<div id="historico" class="historico">
Nenhum resultado registrado.
</div>

</div>

<div class="card">

<h2>🔥 Melhores sinais</h2>

<div id="sinais">
Registre pelo menos 8 giros.
</div>

</div>

<div class="card">

<h2>📈 Estatísticas</h2>

<div id="estatisticas">
Sinais: 0<br>
WIN: 0<br>
LOSS: 0
</div>

</div>

<div class="card">

<button class="limpar" onclick="limparHistorico()">
🗑️ LIMPAR HISTÓRICO
</button>

</div>

</div>

<script>

/*
ORDEM PADRÃO DA RODA
Roleta de zero único.
Posteriormente podemos colocar
a ordem específica da sua mesa.
*/

const roda = [
0,32,15,19,4,21,2,25,17,
34,6,27,13,36,11,30,8,23,
10,5,24,16,33,1,20,14,31,
9,22,18,29,7,28,12,35,3,26
];

/*
NÚMEROS VERMELHOS
*/

const vermelhos = new Set([
1,3,5,7,9,12,14,16,18,
19,21,23,25,27,30,32,34,36
]);

let historico =
JSON.parse(localStorage.getItem("roleta_historico")) || [];


/*
CRIAR BOTÕES 0-36
*/

function criarBotoes() {

    const area =
    document.getElementById("numeros");

    for(let numero = 0; numero <= 36; numero++) {

        const botao =
        document.createElement("button");

        botao.innerText = numero;

        if(numero === 0) {

            botao.className = "zero";

        } else if(vermelhos.has(numero)) {

            botao.className = "vermelho";

        } else {

            botao.className = "numero";

        }

        botao.onclick = function() {

            registrarResultado(numero);

        };

        area.appendChild(botao);
    }
}


/*
REGISTRAR GIRO
*/

function registrarResultado(numero) {

    historico.unshift(numero);

    /*
    Mantém somente os últimos 100 giros
    */

    if(historico.length > 100) {

        historico.pop();

    }

    localStorage.setItem(
        "roleta_historico",
        JSON.stringify(historico)
    );

    atualizarTela();
}


/*
PEGAR VIZINHOS
*/

function obterVizinhos(numero) {

    const posicao =
    roda.indexOf(numero);

    if(posicao === -1) {

        return [];

    }

    const resultado = [];

    for(let i = -3; i <= 3; i++) {

        let indice =
        (posicao + i + roda.length)
        % roda.length;

        resultado.push(roda[indice]);

    }

    return resultado;
}


/*
CALCULAR SCORE
*/

function calcularScore(numero) {

    if(historico.length < 8) {

        return 0;

    }

    const vizinhos =
    obterVizinhos(numero);

    const ultimos =
    historico.slice(0,30);

    /*
    Quantas vezes a região apareceu
    */

    let ocorrenciasRegiao = 0;

    ultimos.forEach(n => {

        if(vizinhos.includes(n)) {

            ocorrenciasRegiao++;

        }

    });


    /*
    Quantas vezes o foco apareceu
    */

    let ocorrenciasFoco =
    ultimos.filter(n => n === numero).length;


    /*
    Frequência da região
    */

    let frequenciaRegiao =
    (ocorrenciasRegiao / ultimos.length) * 100;


    /*
    Frequência do foco
    */

    let frequenciaFoco =
    (ocorrenciasFoco / ultimos.length) * 100;


    /*
    Recência
    */

    let recencia = 0;

    for(let i = 0; i < Math.min(10, historico.length); i++) {

        if(vizinhos.includes(historico[i])) {

            recencia++;

        }

    }


    /*
    SCORE

    Região = 50%
    Foco = 20%
    Recência = 30%
    */

    let score =
    (frequenciaRegiao * 0.5) +
    (frequenciaFoco * 0.2) +
    ((recencia / 10) * 100 * 0.3);


    /*
    Limita entre 0 e 100
    */

    score =
    Math.min(100, Math.round(score));


    return score;
}


/*
GERAR OS 3 MELHORES SINAIS
*/

function gerarSinais() {

    if(historico.length < 8) {

        return [];

    }

    const candidatos = [];

    roda.forEach(numero => {

        const score =
        calcularScore(numero);

        candidatos.push({

            numero: numero,

            score: score,

            vizinhos:
            obterVizinhos(numero)

        });

    });


    /*
    Ordenar pelo maior Score
    */

    candidatos.sort(
        (a,b) => b.score - a.score
    );


    /*
    Evitar sinais muito próximos
    */

    const selecionados = [];

    for(const candidato of candidatos) {

        let muitoProximo = false;

        for(const escolhido of selecionados) {

            const grupo =
            obterVizinhos(escolhido.numero);

            if(grupo.includes(candidato.numero)) {

                muitoProximo = true;

            }

        }

        if(!muitoProximo) {

            selecionados.push(candidato);

        }

        if(selecionados.length === 3) {

            break;

        }

    }

    return selecionados;
}


/*
MOSTRAR SINAIS
*/

function mostrarSinais() {

    const area =
    document.getElementById("sinais");

    const sinais =
    gerarSinais();

    if(sinais.length === 0) {

        area.innerHTML =
        "⚪ SEM SINAL — registre mais giros.";

        return;

    }


    area.innerHTML = "";


    sinais.forEach((sinal,index) => {

        let nivel;

        let classe;


        if(sinal.score >= 80) {

            nivel = "🔥 SINAL FORTE";

            classe = "";

        } else if(sinal.score >= 60) {

            nivel = "🟢 SINAL FAVORÁVEL";

            classe = "";

        } else {

            nivel = "🟡 AGUARDAR CONFIRMAÇÃO";

            classe = "fraco";

        }


        const div =
        document.createElement("div");

        div.className =
        "sinal " + classe;


        div.innerHTML = `

        <h3>
        ${index + 1}️⃣ ${nivel}
        </h3>

        <div class="score">
        Score: ${sinal.score}/100
        </div>

        <p>
        🎯 <b>FOCO:</b>
        ${sinal.numero}
        </p>

        <p>
        🔢 <b>3 VIZINHOS DE CADA LADO:</b>
        </p>

        <div class="vizinhos">
        ${sinal.vizinhos.join(" • ")}
        </div>

        `;

        area.appendChild(div);

    });

}


/*
MOSTRAR HISTÓRICO
*/

function mostrarHistorico() {

    const area =
    document.getElementById("historico");

    if(historico.length === 0) {

        area.innerHTML =
        "Nenhum resultado registrado.";

        return;

    }


    area.innerHTML =
    historico
    .slice(0,30)
    .map(numero => {

        let emoji =
        numero === 0
        ? "🟢"
        : vermelhos.has(numero)
        ? "🔴"
        : "⚫";

        return `
        <span class="item">
        ${numero} ${emoji}
        </span>
        `;

    })
    .join("");

}


/*
ATUALIZAR TELA
*/

function atualizarTela() {

    mostrarHistorico();

    mostrarSinais();

}


/*
LIMPAR
*/

function limparHistorico() {

    if(confirm(
        "Deseja apagar todos os resultados?"
    )) {

        historico = [];

        localStorage.removeItem(
            "roleta_historico"
        );

        atualizarTela();

    }

}


/*
INICIAR
*/

criarBotoes();

atualizarTela();

</script>

</body>
</html>

import time
 
t = time.localtime(time.time())
localtime = time.asctime(t)
str = "Current Time:" + time.asctime(t)
 
print(str)