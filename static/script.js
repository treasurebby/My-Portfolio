async function handleCommand(cmd) {
    if (cmd === "clear") {
        output.innerHTML = "";
        return;
    }
    const res = await fetch("/command", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: `cmd=${cmd}`
    });
    const data = await res.json();
    output.innerHTML += `<div>${data.response}</div>`;
}