const shareStatus = (container, message) => {
    const status = container.querySelector(".article-share-status");
    if (status) status.textContent = message;
};

const copyArticleLink = async (container, url) => {
    try {
        if (navigator.clipboard?.writeText) {
            await navigator.clipboard.writeText(url);
        } else {
            const input = document.createElement("textarea");
            input.value = url;
            input.setAttribute("readonly", "");
            input.style.position = "fixed";
            input.style.opacity = "0";
            document.body.append(input);
            input.select();
            const copied = document.execCommand("copy");
            input.remove();
            if (!copied) throw new Error("copy command was rejected");
        }
        shareStatus(container, "Link copied!");
    } catch (error) {
        shareStatus(container, "Copy is unavailable. Use your browser's address bar.");
    }
};

document.querySelectorAll("[data-share-article]").forEach((container) => {
    const url = container.dataset.shareUrl;
    const title = container.dataset.shareTitle;
    const toggle = container.querySelector(".article-share-toggle");
    const panel = container.querySelector(".article-share-panel");
    const emailLink = container.querySelector("[data-share-email]");
    const nativeButton = container.querySelector("[data-share-native]");

    if (!url || !title || !toggle || !panel || !emailLink) throw new Error("Invalid article share component markup");

    const encodedUrl = encodeURIComponent(url);
    const encodedTitle = encodeURIComponent(title);
    container.querySelector("[data-share-facebook]").href = `https://www.facebook.com/sharer/sharer.php?u=${encodedUrl}`;
    container.querySelector("[data-share-whatsapp]").href = `https://wa.me/?text=${encodedTitle}%20${encodedUrl}`;
    emailLink.href = `mailto:?subject=${encodedTitle}&body=${encodedUrl}`;

    toggle.addEventListener("click", () => {
        const expanded = toggle.getAttribute("aria-expanded") === "true";
        toggle.setAttribute("aria-expanded", String(!expanded));
        panel.hidden = expanded;
        shareStatus(container, "");
    });

    container.querySelector("[data-share-copy]").addEventListener("click", () => copyArticleLink(container, url));
    emailLink.addEventListener("click", () => {
        shareStatus(container, "Your email app should open. If it doesn't, use Copy Link.");
    });

    if (typeof navigator.share === "function" && nativeButton) {
        nativeButton.hidden = false;
        nativeButton.addEventListener("click", async () => {
            try {
                await navigator.share({title, url});
                shareStatus(container, "Shared.");
            } catch (error) {
                if (error?.name !== "AbortError") {
                    shareStatus(container, "Sharing is unavailable. Try Copy Link instead.");
                }
            }
        });
    }
});
