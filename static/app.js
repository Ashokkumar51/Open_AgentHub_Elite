async function sendQuery() {

    const query = document.getElementById("query").value;

    const response = await fetch(`/query?query=${query}`, {
        method: "POST"
    });

    const data = await response.json();

    document.getElementById("result").innerHTML =
        `
        <h3>Selected Agent:</h3> ${data.selected_agent}
        <h3>Response:</h3> ${data.response}
        <h3>Latency:</h3> ${data.latency.toFixed(2)} sec
        <h3>Tokens:</h3> ${data.tokens}
        <h3>Estimated Cost:</h3> $${data.cost.toFixed(6)}
        <h3>Confidence:</h3> ${(data.confidence * 100).toFixed(1)}%
        `;
}
