function pad(num) {
    return num.toString().padStart(2, '0');
}

function updateTimer() {
    fetch('/api/timer')
        .then(res => res.json())
        .then(data => {
            const min = Math.floor(data.remaining / 60);
            const sec = data.remaining % 60;
            document.getElementById('timer').textContent = `${pad(min)}:${pad(sec)}`;
            const modeLabel = data.mode === 'work' ? '作業' : '休憩';
            document.getElementById('mode').textContent = `モード: ${modeLabel}`;
        })
        .catch(err => console.error(err));
}

function startWorkTimer() {
    fetch('/api/timer/start?mode=work', { method: 'POST' }).then(updateTimer);
}

function startBreakTimer() {
    fetch('/api/timer/start?mode=break', { method: 'POST' }).then(updateTimer);
}

function stopTimer() {
    fetch('/api/timer/stop', { method: 'POST' }).then(updateTimer);
}

function resetTimer() {
    fetch('/api/timer/reset', { method: 'POST' }).then(updateTimer);
}

setInterval(updateTimer, 1000);
updateTimer();
