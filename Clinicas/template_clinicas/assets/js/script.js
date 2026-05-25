document.addEventListener("DOMContentLoaded", function () {
    const sidebarCollapse = document.getElementById('sidebarCollapse');
    const sidebar = document.getElementById('sidebar');

    // Função de Toggle do Menu
    sidebarCollapse.addEventListener('click', function () {
        sidebar.classList.toggle('collapsed');
    });

    // Mock de dados para a tabela
    const pacientes = [
        { nome: "Julia Santos", hora: "14:00", tipo: "Check-up", status: "Confirmado", cor: "success" },
        { nome: "Marcos Viana", hora: "14:45", tipo: "Retorno", status: "Aguardando", cor: "warning" },
        { nome: "Elisa Rocha", hora: "15:30", tipo: "Consulta", status: "Confirmado", cor: "success" }
    ];

    const tableBody = document.getElementById('tableBody');

    pacientes.forEach(p => {
        const row = `
            <tr>
                <td class="fw-bold">${p.nome}</td>
                <td>${p.hora}</td>
                <td>${p.tipo}</td>
                <td><span class="badge bg-${p.cor}">${p.status}</span></td>
            </tr>
        `;
        tableBody.innerHTML += row;
    });
});