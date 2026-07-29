// ===================================
// NexaAlarm Main JavaScript
// ===================================

// -------------------------
// Live Clock
// -------------------------

function updateClock() {

    const now = new Date();

    const liveClock = document.getElementById("liveClock");
    const todayDate = document.getElementById("todayDate");
    const greeting = document.getElementById("greeting");

    if (liveClock) {
        liveClock.textContent = now.toLocaleTimeString();
    }

    if (todayDate) {
        todayDate.textContent = now.toLocaleDateString("en-US", {
            weekday: "long",
            year: "numeric",
            month: "long",
            day: "numeric"
        });
    }

    if (greeting) {

        let text = "Good Evening";

        if (now.getHours() < 12)
            text = "Good Morning";
        else if (now.getHours() < 18)
            text = "Good Afternoon";

        greeting.textContent = text + " 👋";
    }

}

updateClock();
setInterval(updateClock, 1000);


// -------------------------
// Theme Toggle
// -------------------------

const themeBtn = document.getElementById("themeToggle");

if (themeBtn) {

    themeBtn.addEventListener("click", function () {

        document.body.classList.toggle("light-mode");

    });

}


// -------------------------
// Stopwatch
// -------------------------

let stopwatchSeconds = 0;
let stopwatchRunning = false;
let stopwatchInterval = null;

const stopwatchDisplay = document.getElementById("stopwatchDisplay");

const startBtn = document.getElementById("startStopwatch");
const pauseBtn = document.getElementById("pauseStopwatch");
const resetBtn = document.getElementById("resetStopwatch");


function updateStopwatch() {

    if (!stopwatchDisplay) return;

    let hours = Math.floor(stopwatchSeconds / 3600);

    let minutes = Math.floor((stopwatchSeconds % 3600) / 60);

    let seconds = stopwatchSeconds % 60;

    stopwatchDisplay.textContent =
        String(hours).padStart(2, "0") + ":" +
        String(minutes).padStart(2, "0") + ":" +
        String(seconds).padStart(2, "0");

}


if (startBtn) {

    startBtn.addEventListener("click", function () {

        if (stopwatchRunning) return;

        stopwatchRunning = true;

        stopwatchInterval = setInterval(function () {

            stopwatchSeconds++;

            updateStopwatch();

        }, 1000);

    });

}


if (pauseBtn) {

    pauseBtn.addEventListener("click", function () {

        stopwatchRunning = false;

        clearInterval(stopwatchInterval);

    });

}


if (resetBtn) {

    resetBtn.addEventListener("click", function () {

        stopwatchRunning = false;

        clearInterval(stopwatchInterval);

        stopwatchSeconds = 0;

        updateStopwatch();

    });

}

updateStopwatch();

console.log("NexaAlarm JS Loaded Successfully");