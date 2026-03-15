// Função para exibir o nome do arquivo selecionado com ícone de sucesso
function handleFileSelect(inputId, displaySelector, iconColor) {
    const input = document.getElementById(inputId);
    const displayElement = document.querySelector(displaySelector);

    if (!input || !displayElement) return;

    input.addEventListener('change', function (e) {
        const file = e.target.files[0];

        if (file) {
            displayElement.innerHTML = `
                <p style="margin: 0; display: flex; align-items: center; justify-content: center; gap: 0.5.5rem; font-size: 0.875rem; color: ${iconColor}; font-weight: 500;">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-check2-circle" viewBox="0 0 16 16">
                        <path d="M2.5 8a5.5 5.5 0 0 1 8.25-4.764.5.5 0 0 0 .5-.866A6.5 6.5 0 1 0 14.5 8a.5.5 0 0 0-1 0 5.5 5.5 0 1 1-11 0"/>
                        <path d="M15.354 3.354a.5.5 0 0 0-.708-.708L8 9.293 5.354 6.646a.5.5 0 1 0-.708.708l3 3a.5.5 0 0 0 .708 0z"/>
                    </svg>
                    <span>${file.name}</span>
                </p>
            `;
            displayElement.style.display = 'block';
        } else {
            displayElement.innerHTML = '';
            displayElement.style.display = 'none';
        }
    });
}

// Aplica nos dois inputs de arquivo
handleFileSelect('template_contrato_docx', '.feature-file_selected_template_docx', 'rgb(33, 196, 93)');
handleFileSelect('fonte_dados_csv', '.feature-file_selected_template_csv', 'rgb(33, 196, 93)');

const downloadBtn = document.getElementById('downloadBtn');

async function downloadZipContratos() {
    const input_docx = document.getElementById('template_contrato_docx');
    const arquivo_docx = input_docx.files[0]
    const input_csv = document.getElementById('fonte_dados_csv')
    const arquivo_csv = input_csv.files[0]

    const formData = new FormData();
    formData.append('template', arquivo_docx)
    formData.append('fonte_dados', arquivo_csv)

    const url = 'http://127.0.0.1:8000/api/gerar-contratos'
    try {

        const response = await fetch(
            url, {
            method: 'POST',
            body: formData
        })

        const blob = await response.blob()

        const downloadUrl = window.URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = downloadUrl;
        link.download = 'contratos.zip';
        document.body.appendChild(link);
        link.click();
        link.remove();
        console.log('baixado')
    }catch (error){
        console.log(error)
    }
}

downloadBtn.addEventListener('click', downloadZipContratos);

