
// Calculadora de energia elétrica
async function calcularEnergia() {
  let campo = document.getElementById("energia").value;
  let kwh = Number(campo);

  if (campo.trim() === "" || !Number.isFinite(kwh) || kwh < 0) {
    alert("Insira um valor válido.");
    return;
  }

  try {
    const resposta = await fetch("/calcular/energia", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        consumo_kwh: kwh,
      }),
    });

    const dados = await resposta.json();

    if (!resposta.ok) {
      alert(dados.erro || "Erro ao realizar o cálculo.");
      return;
    }

    let resultado = dados.emissao_co2.toFixed(2);

    document.getElementById("resultado-energia").innerText =
      "Resultado: " + resultado + " kg CO2";

    document.getElementById("card-valor-energia").innerText = resultado;

  } catch (erro) {
    alert("Erro ao conectar com a API.");
    console.error(erro);
  }
}


// Calculadora de ar-condicionado
async function calcularAr() {
  let campoPotencia = document.getElementById("potencia-ar").value;
  let campoHoras = document.getElementById("horas-ar").value;

  let potencia = Number(campoPotencia);
  let horas = Number(campoHoras);

  if (
    campoPotencia.trim() === "" ||
    campoHoras.trim() === "" ||
    !Number.isFinite(potencia) ||
    !Number.isFinite(horas) ||
    potencia < 0 ||
    horas < 0
  ) {
    alert("Insira valores válidos.");
    return;
  }

  try {
    const resposta = await fetch("/calcular/ar-condicionado", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        potencia: potencia,
        horas: horas,
      }),
    });

    const dados = await resposta.json();

    if (!resposta.ok) {
      alert(dados.erro || "Erro ao realizar o cálculo.");
      return;
    }

    let resultado = dados.emissao_co2.toFixed(2);

    document.getElementById("resultado-ar").innerText =
      "Resultado: " + resultado + " kg CO2";

    document.getElementById("card-valor-ar").innerText = resultado;

  } catch (erro) {
    alert("Erro ao conectar com a API.");
    console.error(erro);
  }
}


// Controle de tamanho da fonte

const FONTE_MIN = 80;
const FONTE_MAX = 200;
const FONTE_PASSO = 10;
const FONTE_PADRAO = 100;

let tamanhoFonte = FONTE_PADRAO;


// Aplica o tamanho da fonte
function aplicarTamanhoFonte() {
  document.documentElement.style.fontSize = tamanhoFonte + "%";

  document.getElementById("status-fonte").textContent =
    tamanhoFonte + "%";

  document.getElementById("diminuir-fonte").disabled =
    tamanhoFonte <= FONTE_MIN;

  document.getElementById("aumentar-fonte").disabled =
    tamanhoFonte >= FONTE_MAX;

  try {
    localStorage.setItem("greenfrost-fonte", tamanhoFonte);
  } catch (e) {
    // Ignora caso o navegador bloqueie o armazenamento
  }
}


// Aumenta o tamanho da fonte
function aumentarFonte() {
  if (tamanhoFonte < FONTE_MAX) {
    tamanhoFonte += FONTE_PASSO;
    aplicarTamanhoFonte();
  }
}


// Diminui o tamanho da fonte
function diminuirFonte() {
  if (tamanhoFonte > FONTE_MIN) {
    tamanhoFonte -= FONTE_PASSO;
    aplicarTamanhoFonte();
  }
}


// Restaura o tamanho padrão
function resetarFonte() {
  tamanhoFonte = FONTE_PADRAO;
  aplicarTamanhoFonte();
}


// Eventos dos botões de acessibilidade
document.getElementById("aumentar-fonte")
  .addEventListener("click", aumentarFonte);

document.getElementById("diminuir-fonte")
  .addEventListener("click", diminuirFonte);

document.getElementById("resetar-fonte")
  .addEventListener("click", resetarFonte);


// Recupera a preferência salva na última visita
try {
  const salvo = Number(localStorage.getItem("greenfrost-fonte"));

  if (salvo >= FONTE_MIN && salvo <= FONTE_MAX) {
    tamanhoFonte = salvo;
  }
} catch (e) {
  // Utiliza o tamanho padrão
}

aplicarTamanhoFonte();
