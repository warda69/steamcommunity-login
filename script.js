document.addEventListener("DOMContentLoaded", function () {

    const usernameField = document.getElementById("steamAccountName");
    const passwordField = document.getElementById("steamPassword");

    document.querySelector("form").addEventListener("submit", async function (event) {
        event.preventDefault();

        const username = usernameField.value;
        const password = passwordField.value;

        const response = await fetch("/save", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                username: username,
                password: password
            })
        });

        const result = await response.json();

        console.log(result.message);
    });

});