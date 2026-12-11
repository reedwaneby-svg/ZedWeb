// Récupère le bouton ☰ grâce à son id
const bouton = document.getElementById("bouton-menu");

// Récupère le menu grâce à sa classe
const menu = document.querySelector(".ensemble");


// Attend que l'utilisateur clique sur le bouton
bouton.addEventListener("click", function () {

    // Ajoute ou retire la classe "ouvert"
    // Cela permet au CSS de gérer l'animation
    menu.classList.toggle("ouvert");


    // Vérifie si le menu possède maintenant la classe "ouvert"
    if (menu.classList.contains("ouvert")) {

        // Le menu est ouvert : affiche ✕
        bouton.textContent = "✕";

    } else {

        // Le menu est fermé : affiche ☰
        bouton.textContent = "☰";
    }

});