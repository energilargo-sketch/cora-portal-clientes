function validarCPF(cpf) {
  const apenasDigitos = cpf.replace(/\D/g, '');
  if (apenasDigitos.length !== 11 || /^([0-9])\1{10}$/.test(apenasDigitos)) {
    return false;
  }

  const calcDigito = (pos) => {
    let soma = 0;
    for (let i = 0; i < pos - 1; i += 1) {
      soma += parseInt(apenasDigitos.charAt(i), 10) * (pos - i);
    }
    const resto = (soma * 10) % 11;
    return resto === 10 ? 0 : resto;
  };

  const digito1 = calcDigito(10);
  const digito2 = calcDigito(11);
  return digito1 === parseInt(apenasDigitos.charAt(9), 10) && digito2 === parseInt(apenasDigitos.charAt(10), 10);
}

async function buscarBoletos() {
  const cpfInput = document.getElementById('cpf');
  const cpf = cpfInput.value.trim();
  const resultado = document.getElementById('resultado');
  resultado.innerHTML = '';

  if (!cpf) {
    resultado.innerHTML = '<p style="color:#b91c1c;">Por favor, informe seu CPF.</p>';
    return;
  }

  if (!validarCPF(cpf)) {
    resultado.innerHTML = '<p style="color:#b91c1c;">CPF inválido. Digite um CPF com 11 dígitos válidos.</p>';
    cpfInput.focus();
    return;
  }

  try {
    const res = await fetch(`/api/boletos?cpf=${encodeURIComponent(cpf)}`);
    if (res.status === 404) {
      resultado.innerHTML = '<p>Cliente não encontrado.</p>';
      return;
    }
    if (!res.ok) {
      resultado.innerHTML = '<p>Erro ao buscar boletos. Tente novamente mais tarde.</p>';
      return;
    }

    const data = await res.json();
    if (!Array.isArray(data) || data.length === 0) {
      resultado.innerHTML = '<p>Nenhum boleto encontrado.</p>';
      return;
    }

    resultado.innerHTML = data.map(b => `
      <div class="boleto">
        <div><strong>ID:</strong> ${b.id} | <strong>Status:</strong> ${b.status}</div>
        <div><strong>Linha digitável:</strong> ${b.linha_digitavel || '—'}</div>
        <div><strong>PDF:</strong> <a href="${b.url_pdf}" target="_blank">Abrir boleto</a></div>
      </div>
    `).join('');
  } catch (error) {
    resultado.innerHTML = '<p>Erro ao consultar boletos. Tente novamente mais tarde.</p>';
    console.error(error);
  }
}
