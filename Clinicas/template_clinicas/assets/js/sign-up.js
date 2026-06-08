document.addEventListener("DOMContentLoaded", function () {
    const inputTelefone = document.getElementById('telefone');
    const cadastroForm = document.getElementById('cadastroForm');

    // Máscara de Telefone (99) 99999-9999
    inputTelefone.addEventListener('input', (e) => {
        let value = e.target.value.replace(/\D/g, ""); // Remove tudo que não é dígito
        
        if (value.length > 0) {
            value = "(" + value;
        }
        if (value.length > 3) {
            value = value.slice(0, 3) + ") " + value.slice(3);
        }
        if (value.length > 10) {
            value = value.slice(0, 10) + "-" + value.slice(10);
        }
        
        e.target.value = value;
    });

    // Lógica de envio
    cadastroForm.addEventListener('submit', function (event) {
        event.preventDefault();
        
        // Verifica validade do formulário (Bootstrap nativo)
        if (!cadastroForm.checkValidity()) {
            event.stopPropagation();
            return;
        }

        const btn = event.target.querySelector('button');
        btn.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Processando...';
        btn.disabled = true;

        // Simulação de sucesso
        setTimeout(() => {
            alert("Cadastro realizado com sucesso! Redirecionando para o login...");
            window.location.href = "login.html";
        }, 2000);
    });
});