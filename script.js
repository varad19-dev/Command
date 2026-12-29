
const startButton = document.getElementById("start-button");

const statusMessage = document.getElementById("status-message");

startButton.addEventListener("click", function() {

    statusMessage.textContent = "COMMAND ACTIVATED. Prepare for execution.";

});

const standDownButton = document.getElementById("stand-down-button");

const standDownMessage = document.getElementById("stand-down-message");

standDownButton.addEventListener("click", function() {

    standDownMessage.textContent = "STAND DOWN. System deactivated.";

});
