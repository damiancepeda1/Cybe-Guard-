async function loadStats() {
    const response = await fetch("/stats");
    const data = await response.json();

    document.getElementById("total-records").textContent =
        data.total_records;

    document.getElementById("open-ports").textContent =
        data.open_ports;

    document.getElementById("closed-ports").textContent =
        data.closed_ports;

    document.getElementById("security-alerts").textContent =
        data.security_alerts;
}

async function loadNetwork() {
    const response = await fetch("/network");
    const data = await response.json();

    document.getElementById("hostname").textContent =
        "Hostname: " + data.hostname;

    document.getElementById("ip-address").textContent =
        "IP Address: " + data.ip_address;
}

async function loadHistory() {
    const response = await fetch("/history");
    const data = await response.json();

    const history = document.getElementById("scan-history");

    history.innerHTML = "";

    data.forEach(record => {
        const item = document.createElement("div");

        item.className = "history-item";

        item.textContent =
            record.timestamp + " | " + record.result;

        history.appendChild(item);
    });
}

async function runAction(endpoint, button) {
    const originalText = button.textContent;

    button.disabled = true;
    button.textContent = "Running...";

    try {
        const response = await fetch(endpoint, {
            method: "POST"
        });

        if (!response.ok) {
            throw new Error("Request failed");
        }

        await loadStats();
        await loadHistory();
        await loadPorts();
        await loadChart();
    } catch (error) {
        alert("Operation failed: " + error.message);

    } finally {
        button.disabled = false;
        button.textContent = originalText;
    }
}

document.getElementById("scan-button")
    .addEventListener("click", function() {
        runAction("/scan", this);
    });

document.getElementById("alert-button")
    .addEventListener("click", function() {
        runAction("/alerts", this);
    });

loadStats();
loadNetwork();
loadHistory();


let monitorTimer = null;
let scanRunning = false;

async function automaticScan() {
    if (scanRunning) {
        return;
    }

    scanRunning = true;

    try {
        const response = await fetch("/scan", {
            method: "POST"
        });

        if (!response.ok) {
            throw new Error("Scan failed");
        }

        await loadStats();
        await loadHistory();
        await loadPorts();
        await loadChart();

    } catch (error) {
        console.error(error);
        stopMonitoring();
        document.getElementById("monitor-status").textContent =
            "Monitoring: Error";

    } finally {
        scanRunning = false;
    }
}

function startMonitoring() {
    if (monitorTimer !== null) {
        return;
    }

    const interval = Number(
        document.getElementById("scan-interval").value
    );

    monitorTimer = setInterval(automaticScan, interval);

    document.getElementById("monitor-status").textContent =
        "Monitoring: Active";

    automaticScan();
}

function stopMonitoring() {
    clearInterval(monitorTimer);
    monitorTimer = null;

    document.getElementById("monitor-status").textContent =
        "Monitoring: Inactive";
}

document.getElementById("start-monitor")
    .addEventListener("click", startMonitoring);

document.getElementById("stop-monitor")
    .addEventListener("click", stopMonitoring);


async function loadPorts() {
    const response = await fetch("/ports");

    if (!response.ok) {
        throw new Error("Unable to load ports");
    }

    const data = await response.json();
    const table = document.getElementById("port-table");

    table.innerHTML = "";

    data.forEach(port => {
        const row = document.createElement("tr");

        const values = [
            port.port,
            port.service,
            port.status,
            port.last_checked || "Never",
            port.risk,
            port.recommendation
        ];

        values.forEach((value, index) => {
            const cell = document.createElement("td");

            cell.textContent = value;

            if (index === 2) {
                if (port.status === "Open") {
                    cell.className = "status-open";
                } else if (port.status === "Unknown") {
                    cell.className = "status-unknown";
                } else {
                    cell.className = "status-closed";
                }
            }

            if (index === 4) {
                cell.className = "risk-" + port.risk.toLowerCase();
            }

            row.appendChild(cell);
        });

        table.appendChild(row);
    });
}

loadPorts();


let portChart = null;

async function loadChart() {
    const response = await fetch("/stats");

    if (!response.ok) {
        throw new Error("Unable to load chart data");
    }

    const data = await response.json();
    const canvas = document.getElementById("portChart");

    if (portChart) {
        portChart.destroy();
    }

    portChart = new Chart(canvas, {
        type: "doughnut",

        data: {
            labels: ["Open", "Closed or unavailable"],

            datasets: [{
                data: [
                    data.open_ports,
                    data.closed_ports
                ],

                backgroundColor: [
                    "#fbbf24",
                    "#22c55e"
                ],

                borderWidth: 0
            }]
        },

        options: {
            responsive: true,

            plugins: {
                legend: {
                    position: "bottom",

                    labels: {
                        color: "#e2e8f0"
                    }
                }
            }
        }
    });
}

loadChart();
