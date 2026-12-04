document.addEventListener("DOMContentLoaded", () => {
    if (["localhost", "127.0.0.1"].includes(window.location.hostname)) {
        document.querySelectorAll('img[src^="https://assets.simplelearningresources.com/"]').forEach((image) => {
            image.src = new URL(image.src).pathname;
        });
    }

    document.querySelectorAll("[data-textbook-reader]").forEach((reader) => {
        const pages = Array.from(reader.querySelectorAll("[data-textbook-reader-page]"));
        const previous = reader.querySelector("[data-textbook-reader-previous]");
        const next = reader.querySelector("[data-textbook-reader-next]");
        const counter = reader.querySelector("[data-textbook-reader-counter]");
        if (!pages.length || !previous || !next || !counter) return;

        let currentPage = 0;
        let touchStartX = null;
        const showPage = (index) => {
            currentPage = Math.max(0, Math.min(index, pages.length - 1));
            pages.forEach((page, pageIndex) => {
                page.hidden = pageIndex !== currentPage;
            });
            previous.disabled = currentPage === 0;
            next.disabled = currentPage === pages.length - 1;
            counter.textContent = `Page ${currentPage + 1} of ${pages.length}`;
        };

        previous.addEventListener("click", () => showPage(currentPage - 1));
        next.addEventListener("click", () => showPage(currentPage + 1));
        reader.addEventListener("keydown", (event) => {
            if (event.key === "ArrowLeft") {
                event.preventDefault();
                showPage(currentPage - 1);
            } else if (event.key === "ArrowRight") {
                event.preventDefault();
                showPage(currentPage + 1);
            }
        });
        reader.addEventListener("touchstart", (event) => {
            touchStartX = event.changedTouches[0]?.clientX ?? null;
        }, {passive:true});
        reader.addEventListener("touchend", (event) => {
            if (touchStartX === null) return;
            const distance = (event.changedTouches[0]?.clientX ?? touchStartX) - touchStartX;
            touchStartX = null;
            if (Math.abs(distance) < 45) return;
            showPage(currentPage + (distance < 0 ? 1 : -1));
        }, {passive:true});
        showPage(0);
    });

    const navigation = document.querySelector(".main-nav");
    const toggle = navigation?.querySelector(".mobile-menu-toggle");
    const mobileQuery = window.matchMedia("(max-width: 768px)");
    if (!navigation || !toggle) return;

    // Keep the existing resource navigation and add the two site sections as peers.
    const aboutLink = navigation.querySelector('.nav-links > a[href="/about.html"]');
    if (aboutLink) {
        [
            ["/blog/", "Blog"],
            ["/exclusive-printables/", "Exclusive Printables"]
        ].forEach(([href, label]) => {
            const link = document.createElement("a");
            link.href = href;
            link.textContent = label;
            aboutLink.before(link);
        });
    }

    const closeNavigation = () => {
        navigation.classList.remove("mobile-menu-open");
        navigation.querySelectorAll(".dropdown").forEach((dropdown) => {
            dropdown.classList.remove("mobile-dropdown-open");
            dropdown.querySelector(":scope > a").setAttribute("aria-expanded", "false");
        });
        toggle.setAttribute("aria-expanded", "false");
        toggle.setAttribute("aria-label", "Open navigation menu");
    };

    toggle.addEventListener("click", () => {
        const isOpen = navigation.classList.toggle("mobile-menu-open");
        toggle.setAttribute("aria-expanded", String(isOpen));
        toggle.setAttribute("aria-label", isOpen ? "Close navigation menu" : "Open navigation menu");
    });

    navigation.querySelectorAll(".dropdown > a").forEach((trigger) => {
        const dropdown = trigger.parentElement;
        trigger.setAttribute("aria-haspopup", "true");
        trigger.setAttribute("aria-expanded", "false");
        dropdown.addEventListener("focusin", () => {
            if (!mobileQuery.matches) trigger.setAttribute("aria-expanded", "true");
        });
        dropdown.addEventListener("focusout", (event) => {
            if (!mobileQuery.matches && !dropdown.contains(event.relatedTarget)) {
                trigger.setAttribute("aria-expanded", "false");
            }
        });
        trigger.addEventListener("click", (event) => {
            if (!mobileQuery.matches) return;
            event.preventDefault();
            const isOpen = dropdown.classList.toggle("mobile-dropdown-open");
            trigger.setAttribute("aria-expanded", String(isOpen));
        });
    });

    mobileQuery.addEventListener("change", (event) => {
        if (!event.matches) closeNavigation();
    });
});
