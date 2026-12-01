
document.addEventListener("DOMContentLoaded", function () {
    const campoBusca = document.querySelector(
        '.barra-busca input[name="q"]'
    );

    const formulario = document.querySelector(".barra-busca");

    if (!campoBusca || !formulario) {
        return;
    }

    let temporizador;

    campoBusca.addEventListener("input", function () {
        clearTimeout(temporizador);

        temporizador = setTimeout(function () {
            formulario.requestSubmit();
        }, 400);
    });
});
