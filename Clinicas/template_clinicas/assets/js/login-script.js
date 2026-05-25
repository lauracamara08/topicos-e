document.addEventListener("DOMContentLoaded", function () {
    const loginForm = document.getElementById('loginForm');

    loginForm.addEventListener('submit', function (event) {
        event.preventDefault(); // Impede o recarregamento da página

        const usuario = document.getElementById('usuario').value;
        const senha = document.getElementById('senha').value;

        // Simulação de validação
        if (usuario === "admin" && senha === "1234") {
            // Mensagem de sucesso (opcional)
            const btn = event.target.querySelector('button');
            btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Autenticando...';
            btn.disabled = true;

            // Redireciona para o dashboard após 1.5 segundos
            setTimeout(() => {
                window.location.href = "index.html"; 
            }, 1500);
        } else {
            alert("Usuário ou senha inválidos! (Dica: use admin/1234)");
        }
    });
});