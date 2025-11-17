document.addEventListener("DOMContentLoaded", function () {

    // Auto hide after 3 seconds
    setTimeout(function () {
        document.querySelectorAll(".message-box").forEach(function (msg) {
            msg.classList.add("fade-out");
            setTimeout(() => msg.remove(), 500);
        });
    }, 3000);

});
