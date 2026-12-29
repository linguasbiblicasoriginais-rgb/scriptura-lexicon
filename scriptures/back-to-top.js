/* Retorno ao topo independente do menu e da rota atual. */
(function () {
    "use strict";

    const button = document.getElementById("back-to-top");
    if (!button) return;

    const visibilityThreshold = 320;
    // Na tela dividida, quem rola é o body, e não a janela.
    function refreshVisibility() {
        button.hidden = Math.max(window.scrollY, document.body.scrollTop) <= visibilityThreshold;
    }

    button.addEventListener("click", () => {
        const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        const behavior = reducedMotion ? "instant" : "smooth";
        window.scrollTo({ top: 0, behavior });
        document.body.scrollTo({ top: 0, behavior });
    });

    window.addEventListener("scroll", refreshVisibility, { passive: true });
    document.body.addEventListener("scroll", refreshVisibility, { passive: true });
    window.addEventListener("pageshow", refreshVisibility);
    window.addEventListener("load", refreshVisibility);
    refreshVisibility();
})();
