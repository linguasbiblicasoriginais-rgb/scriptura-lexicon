"use strict";
/* Leitura em tela dividida: a referência clicada num verbete do BDB abre à direita,
 * e o verbete continua à esquerda no mesmo ponto de leitura.
 *
 * O painel é um iframe do próprio Scriptura Lexicon (mesma origem), identificado por window.name.
 * Este arquivo roda nos dois lados: na página principal, controla a divisão; no painel, mostra o destino
 * e devolve à página principal os cliques em novas referências, para que haja um único histórico. */
(function () {
    const PANE_NAME = "scriptura-painel-referencia";
    const TIMEOUT = 30000;
    const CARDS = '.entry-card[id^="entry-bdbh-"], .entry-card[id^="entry-bdba-"]';
    const root = document.documentElement;

    /* ---------- Referências ---------- */

    /* Nomes usados em data-ref pelos artigos ainda não traduzidos, cujos links vêm crus da fonte. */
    const sourceBooks = Object.freeze({
        "Genesis": ["GEN", "Gn"], "Exodus": ["EXO", "Êx"], "Leviticus": ["LEV", "Lv"],
        "Numbers": ["NUM", "Nm"], "Deuteronomy": ["DEU", "Dt"], "Joshua": ["JOS", "Js"],
        "Judges": ["JDG", "Jz"], "Ruth": ["RUT", "Rt"], "I Samuel": ["1SA", "1Sm"],
        "II Samuel": ["2SA", "2Sm"], "I Kings": ["1KI", "1Rs"], "II Kings": ["2KI", "2Rs"],
        "I Chronicles": ["1CH", "1Cr"], "II Chronicles": ["2CH", "2Cr"], "Ezra": ["EZR", "Ed"],
        "Nehemiah": ["NEH", "Ne"], "Esther": ["EST", "Et"], "Job": ["JOB", "Jó"],
        "Psalms": ["PSA", "Sl"], "Proverbs": ["PRO", "Pv"], "Ecclesiastes": ["ECC", "Ec"],
        "Song of Songs": ["SNG", "Ct"], "Isaiah": ["ISA", "Is"], "Jeremiah": ["JER", "Jr"],
        "Lamentations": ["LAM", "Lm"], "Ezekiel": ["EZK", "Ez"], "Daniel": ["DAN", "Dn"],
        "Hosea": ["HOS", "Os"], "Joel": ["JOL", "Jl"], "Amos": ["AMO", "Am"],
        "Obadiah": ["OBA", "Ob"], "Jonah": ["JON", "Jn"], "Micah": ["MIC", "Mq"],
        "Nahum": ["NAM", "Na"], "Habakkuk": ["HAB", "Hc"], "Zephaniah": ["ZEP", "Sf"],
        "Haggai": ["HAG", "Ag"], "Zechariah": ["ZEC", "Zc"], "Malachi": ["MAL", "Ml"],
        "The Book of Maccabees I (Kahana Translation)": ["1MA", "1Mc"],
        "The Book of Maccabees II": ["2MA", "2Mc"]
    });

    function lexiconReference(lemma, aramaic) {
        return { type: "bdb", lemma, aramaic, title: (aramaic ? "BDB aramaico · " : "BDB · ") + lemma };
    }

    /* Traduz o link num destino do acervo; null quando não é uma referência do BDB. */
    function referenceFrom(link) {
        const href = link.getAttribute("href") || "";
        if (/^#(?:escrituras|apocrifos)\/[A-Z0-9]+\/[A-Z0-9_]+\.\d+\.\d+$/.test(href)) {
            return { type: "bible", hash: href,
                title: link.dataset.bdbhCitation || link.textContent.trim() };
        }
        if (link.dataset.bdbhLemma) {
            return lexiconReference(link.dataset.bdbhLemma, link.dataset.bdbhDictionary === "aramaico");
        }
        const source = link.dataset.ref || "";
        if (!href.startsWith("/") || !source) return null;
        const entry = /^BDB( Aramaic)?, (.+)$/.exec(source);
        if (entry) return lexiconReference(entry[2], Boolean(entry[1]));
        const verse = /^(.+?) (\d+)(?::(\d+))?(?:-[\d:]+)?$/.exec(source);
        const book = verse && Object.hasOwn(sourceBooks, verse[1]) ? sourceBooks[verse[1]] : null;
        if (!book) {
            return { type: "missing", title: link.textContent.trim() || source,
                message: "Esta obra ainda não faz parte do Scriptura Lexicon." };
        }
        const prefix = /MA$/.test(book[0]) ? "#apocrifos/LXX/" : "#escrituras/UXLC/";
        return { type: "bible",
            hash: prefix + book[0] + "." + verse[2] + "." + (verse[3] || "1"),
            title: book[1] + " " + verse[2] + (verse[3] ? "." + verse[3] : "") };
    }

    /* Na fase de captura em window, antes do popup e da navegação comum. Ctrl, Shift e afins ficam com o navegador. */
    function interceptReferences(open) {
        window.addEventListener("click", function (event) {
            if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
            const link = event.target instanceof Element ? event.target.closest("a[href]") : null;
            if (!link || !link.closest(CARDS)) return;
            const reference = referenceFrom(link);
            if (!reference) return;
            event.preventDefault();
            event.stopImmediatePropagation();
            hideTooltip();
            open(reference, link, event.detail === 0);
        }, true);
    }

    function waitUntil(find, current) {
        return new Promise(function (resolve) {
            const limit = Date.now() + TIMEOUT;
            (function poll() {
                const found = current() ? find() : null;
                if (found || !current() || Date.now() > limit) resolve(found);
                else window.setTimeout(poll, 50);
            })();
        });
    }

    /* ---------- Lado direito: painel ---------- */

    function startPane(host) {
        root.classList.add("scriptura-painel");
        let request = 0;

        async function showBible(reference, current) {
            history.replaceState(null, "", reference.hash);
            if (!window.ScripturaSections.handleHash()) throw Error("Destino inválido: " + reference.hash);
            const selected = await waitUntil(
                () => document.querySelector("#scripture-text .scripture-verse-selected"), current);
            if (!current()) return;
            if (!selected) throw Error("Passagem não carregada: " + reference.hash);
            selected.scrollIntoView({ block: "center", behavior: "instant" });
        }

        async function showEntry(reference, current) {
            await window.ScripturaLexiconSearch.ready;
            if (!current()) return;
            selectDictionary(reference.aramaic ? "aramaico" : "hebraico", { updateHash: true, focusSearch: false });
            const found = await window.ScripturaOpenBdbEntry(reference.lemma, reference.aramaic);
            /* Sem o verbete exato, ficam à vista os resultados da pesquisa do lema. */
            const card = found ? await waitUntil(
                () => document.querySelector(".entry-card:not([hidden])"), current) : null;
            if (current()) (card || document.body).scrollIntoView({ block: "start", behavior: "instant" });
        }

        async function show(reference) {
            const ticket = ++request;
            const current = () => ticket === request;
            hideTooltip();
            await (reference.type === "bible" ? showBible : showEntry)(reference, current);
        }

        interceptReferences((reference, link, keyboard) => host.open(reference, null, keyboard));
        window.addEventListener("keydown", function (event) {
            if (event.key !== "Escape") return;
            /* Um popup ou uma leitura paralela abertos no painel fecham primeiro. */
            if (document.querySelector(".lexical-tooltip.visible, .scripture-word-popup:not([hidden])," +
                " .scripture-crossref-panel:not([hidden]), .lx-options:not([hidden])")) return;
            event.preventDefault();
            event.stopImmediatePropagation();
            host.close();
        }, true);
        host.connect({ show, setTheme: theme => applyTheme(theme, false) });
    }

    /* ---------- Lado esquerdo: página principal ---------- */

    function startHost() {
        let pane = null, frame, title, back, status, connected, resolveConnected;
        let origin = null, request = 0;
        const trail = [];

        const isOpen = () => root.classList.contains("scriptura-dividida");

        function build() {
            pane = document.createElement("aside");
            pane.id = "split-pane";
            pane.className = "split-pane";
            pane.setAttribute("aria-label", "Conteúdo da referência");
            pane.innerHTML =
                '<div class="split-pane-bar">' +
                '<button type="button" class="split-pane-back" aria-label="Voltar à referência anterior" title="Referência anterior">←</button>' +
                '<div class="split-pane-title" aria-live="polite"></div>' +
                '<button type="button" class="split-pane-close" aria-label="Fechar a tela dividida" title="Fechar">×</button>' +
                '</div><div class="split-pane-body"><p class="split-pane-status" role="status"></p></div>';
            title = pane.querySelector(".split-pane-title");
            back = pane.querySelector(".split-pane-back");
            status = pane.querySelector(".split-pane-status");
            back.addEventListener("click", function () {
                trail.pop();
                display(trail[trail.length - 1]);
            });
            pane.querySelector(".split-pane-close").addEventListener("click", close);
            document.body.append(pane);
        }

        /* Só na primeira referência; depois o mesmo painel é reaproveitado. */
        function connection() {
            if (connected) return connected;
            connected = new Promise(function (resolve, reject) {
                const timer = window.setTimeout(() => reject(Error("O painel não respondeu.")), TIMEOUT);
                resolveConnected = function (api) {
                    window.clearTimeout(timer);
                    resolve(api);
                };
            });
            connected.catch(function () {
                connected = null;
                frame.remove();
            });
            frame = document.createElement("iframe");
            frame.name = PANE_NAME;
            frame.title = "Conteúdo da referência";
            frame.src = window.location.pathname + window.location.search + "#dicionarios";
            pane.querySelector(".split-pane-body").append(frame);
            return connected;
        }

        async function display(reference) {
            const ticket = ++request;
            title.textContent = reference.title;
            back.disabled = trail.length < 2;
            pane.classList.add("is-pending");
            if (reference.type === "missing") {
                status.textContent = reference.message;
                return;
            }
            status.textContent = "Carregando…";
            try {
                const api = await connection();
                if (ticket !== request) return;
                await api.show(reference);
                if (ticket === request) {
                    pane.classList.remove("is-pending");
                    status.textContent = "";
                }
            } catch (error) {
                if (ticket !== request) return;
                status.textContent = "Não foi possível abrir esta referência. Clique nela novamente para tentar outra vez.";
                console.error("Scriptura Lexicon: tela dividida", error);
            }
        }

        /* ----- Ponto de leitura ----- */

        /* Posição vertical de um elemento ou, sem ele, do texto que está sendo lido. */
        function anchorAt(element) {
            if (element) return () => element.getBoundingClientRect().top;
            const x = document.body.clientWidth / 2;
            for (const share of [.25, .4, .55, .1]) {
                const y = (isOpen() ? document.body.clientHeight : window.innerHeight) * share;
                const position = document.caretPositionFromPoint?.(x, y);
                const caret = position ? null : document.caretRangeFromPoint?.(x, y);
                const node = position ? position.offsetNode : caret?.startContainer;
                if (node?.nodeType !== Node.TEXT_NODE || !node.length) continue;
                const offset = Math.min(position ? position.offset : caret.startOffset, node.length - 1);
                const range = document.createRange();
                range.setStart(node, offset);
                range.setEnd(node, offset + 1);
                return () => range.getBoundingClientRect().top;
            }
            return null;
        }

        /* Dividida a tela, quem rola é o body, para a barra de rolagem ficar junto do verbete. */
        function setOpen(open, element) {
            const top = anchorAt(element), before = top?.();
            const position = isOpen() ? document.body.scrollTop : window.scrollY;
            root.classList.toggle("scriptura-dividida", open);
            const scroller = open ? document.body : window;
            scroller.scrollTo({ top: position, behavior: "instant" });
            if (top) scroller.scrollBy({ top: top() - before, behavior: "instant" });
        }

        function keepVisible(link) {
            const box = link.getBoundingClientRect();
            if (box.top < 12 || box.bottom > document.body.clientHeight - 12) {
                link.scrollIntoView({ block: "center", behavior: "instant" });
            }
        }

        function open(reference, link, keyboard) {
            if (!pane) build();
            if (link) {
                trail.length = 0;
                origin?.classList.remove("split-origin");
                origin = link;
                origin.classList.add("split-origin");
            }
            trail.push(reference);
            if (!isOpen()) setOpen(true, link);
            if (link) keepVisible(link);
            if (keyboard) pane.querySelector(".split-pane-close").focus({ preventScroll: true });
            void display(reference);
        }

        function close() {
            if (!isOpen()) return;
            ++request;
            trail.length = 0;
            setOpen(false, null);
            hideTooltip();
            origin?.classList.remove("split-origin");
            if (origin?.isConnected) {
                origin.focus({ preventScroll: true });
                hideTooltip();
            }
            origin = null;
        }

        interceptReferences(open);
        window.addEventListener("keydown", function (event) {
            if (event.key !== "Escape" || !isOpen() ||
                document.querySelector(".dictionary-drawer.open")) return;
            event.preventDefault();
            event.stopImmediatePropagation();
            close();
        }, true);
        /* Ao sair do dicionário, a divisão deixa de ter sentido. */
        document.addEventListener("scriptura:dictionary-changed", close);
        window.addEventListener("hashchange", close);
        document.addEventListener("click", function (event) {
            if (event.target instanceof Element && event.target.closest("[data-site-section]")) close();
        });
        document.body.addEventListener("scroll", () => { if (isOpen()) hideTooltip(); }, { passive: true });
        new MutationObserver(function () {
            connected?.then(api => api.setTheme(root.dataset.theme), () => {});
        }).observe(root, { attributes: true, attributeFilter: ["data-theme"] });

        window.ScripturaSplit = Object.freeze({
            open, close, connect: api => resolveConnected?.(api)
        });
    }

    let host = null;
    if (window.name === PANE_NAME && window.parent !== window) {
        try { host = window.parent.ScripturaSplit || null; } catch (error) { host = null; }
    }
    if (host) startPane(host);
    else startHost();
})();
