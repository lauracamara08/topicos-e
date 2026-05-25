$(document).ready(function() {
    $('#tabelaPacientes').DataTable({
        // Tradução para PT-BR
        language: {
            url: 'https://cdn.datatables.net/plug-ins/1.13.6/i18n/pt-BR.json'
        },
        // Configurações extras
        responsive: true,
        pageLength: 10, // Quantidade de registros por página
        order: [[0, 'desc']], // Ordenar pela primeira coluna (ID) decrescente
        columnDefs: [
            { orderable: false, targets: 6 } // Desabilita ordenação na coluna de Ações
        ]
    });
});