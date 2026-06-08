document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById('formUnidade');
    const inputCnpj = document.getElementById('cnpj');
    const inputCep = document.getElementById('cep');

    // Máscara CNPJ (00.000.000/0000-00)
    inputCnpj.addEventListener('input', (e) => {
        let value = e.target.value.replace(/\D/g, "");
        value = value.replace(/^(\d{2})(\d)/, "$1.$2");
        value = value.replace(/^(\d{2})\.(\d{3})(\d)/, "$1.$2.$3");
        value = value.replace(/\.(\d{3})(\d)/, ".$1/$2");
        value = value.replace(/(\d{4})(\d)/, "$1-$2");
        e.target.value = value.slice(0, 18);
    });

    // Máscara CEP (00000-000)
    inputCep.addEventListener('input', (e) => {
        let value = e.target.value.replace(/\D/g, "");
        value = value.replace(/^(\d{5})(\d)/, "$1-$2");
        e.target.value = value.slice(0, 9);
    });

    // Validação Bootstrap
    form.addEventListener('submit', function (event) {
        if (!form.checkValidity()) {
            event.preventDefault();
            event.stopPropagation();
        } else {
            event.preventDefault();
            alert("Unidade cadastrada com sucesso!");
        }
        form.classList.add('was-validated');
    }, false);
});