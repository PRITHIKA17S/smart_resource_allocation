window.addEventListener("DOMContentLoaded", () => {
    const cards = document.querySelectorAll(".card");

    cards.forEach(card => {
        const priority = parseFloat(card.querySelector("p:nth-of-type(4)").textContent.split(":")[1].trim());

        // Color code cards based on priority
        if (priority >= 8) {
            card.style.border = "2px solid red";
            card.style.backgroundColor = "#ffe6e6"; // light red
        } else if (priority >= 5) {
            card.style.border = "2px solid orange";
            card.style.backgroundColor = "#fff3e6"; // light orange
        } else {
            card.style.border = "1px solid #ccc";
            card.style.backgroundColor = "#f9f9f9";
        }
    });

    // Optional: Alert animation
    const alerts = document.querySelectorAll(".alert");
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = "0.7";
        }, 1000);
        setTimeout(() => {
            alert.style.opacity = "1";
        }, 2000);
    });
});