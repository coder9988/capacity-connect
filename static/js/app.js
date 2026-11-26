document.addEventListener("click", function (event) {
    const closeButton = event.target.closest(".alert-close");
    if (closeButton) {
        closeButton.closest(".alert").remove();
    }
});

document.addEventListener("submit", function (event) {
    const message = event.target.dataset.confirm;
    if (message && !window.confirm(message)) {
        event.preventDefault();
    }
});

window.setTimeout(function () {
    document.querySelectorAll(".alert").forEach(function (alert) {
        alert.classList.add("alert-fade");
        window.setTimeout(function () {
            alert.remove();
        }, 350);
    });
}, 6000);
