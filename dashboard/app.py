
import os
import re
import socket
import platform
from datetime import datetime

import psutil
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

# ==========================================
# NAGIOS CONFIGURATION
# ==========================================

NAGIOS_STATUS_FILE = os.getenv(
    "NAGIOS_STATUS_FILE",
    "/usr/local/nagios/var/status.dat"
)

WEB_SERVER_HOSTNAME = "infrapilot-web"
APACHE_SERVICE_NAME = "Apache HTTP Service"


# ==========================================
# NAGIOS STATUS READER
# ==========================================

def read_nagios_status():

    result = {
        "monitoring": "UNKNOWN",
        "host": {
            "name": WEB_SERVER_HOSTNAME,
            "status": "UNKNOWN",
            "output": "No host data available"
        },
        "apache": {
            "name": APACHE_SERVICE_NAME,
            "status": "UNKNOWN",
            "output": "No service data available"
        },
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }

    try:

        with open(NAGIOS_STATUS_FILE, "r") as file:
            content = file.read()

        result["monitoring"] = "RUNNING"

        blocks = re.findall(
            r"^(hoststatus|servicestatus)\s*\{(.*?)^\}",
            content,
            re.MULTILINE | re.DOTALL
        )

        for block_type, block_content in blocks:

            fields = {}

            for line in block_content.splitlines():

                if "=" in line:

                    key, value = line.strip().split("=", 1)
                    fields[key] = value

            # Read Web Server host status

            if block_type == "hoststatus":

                if fields.get("host_name") == WEB_SERVER_HOSTNAME:

                    state = fields.get("current_state", "3")

                    host_states = {
                        "0": "UP",
                        "1": "DOWN",
                        "2": "UNREACHABLE"
                    }

                    result["host"]["status"] = host_states.get(
                        state, "UNKNOWN"
                    )

                    result["host"]["output"] = fields.get(
                        "plugin_output", "No output available"
                    )

            # Read Apache service status

            elif block_type == "servicestatus":

                if (
                    fields.get("host_name") == WEB_SERVER_HOSTNAME
                    and fields.get("service_description") == APACHE_SERVICE_NAME
                ):

                    state = fields.get("current_state", "3")

                    service_states = {
                        "0": "OK",
                        "1": "WARNING",
                        "2": "CRITICAL",
                        "3": "UNKNOWN"
                    }

                    result["apache"]["status"] = service_states.get(
                        state, "UNKNOWN"
                    )

                    result["apache"]["output"] = fields.get(
                        "plugin_output", "No output available"
                    )

    except FileNotFoundError:

        result["monitoring"] = "FILE NOT FOUND"

    except PermissionError:

        result["monitoring"] = "PERMISSION DENIED"

    except Exception as error:

        result["monitoring"] = "ERROR"
        result["error"] = str(error)

    return result


# ==========================================
# DASHBOARD FRONTEND
# ==========================================

DASHBOARD_HTML = """

<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1">

    <title>InfraPilot | Monitoring Dashboard</title>

    <style>

        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #101827;
            color: white;
        }

        header {
            background: #1e293b;
            padding: 25px 35px;
            border-bottom: 1px solid #334155;
        }

        h1 {
            margin: 0;
            color: #38bdf8;
            font-size: 32px;
        }

        .subtitle {
            color: #94a3b8;
            margin-top: 8px;
        }

        .container {
            padding: 30px;
        }

        .status {
            background: #064e3b;
            color: #6ee7b7;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 30px;
        }

        h2 {
            margin-bottom: 20px;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(
                auto-fit,
                minmax(220px, 1fr)
            );
            gap: 20px;
        }

        .card,
        .service-card {
            background: #1e293b;
            padding: 22px;
            border-radius: 12px;
            border: 1px solid #334155;
        }

        .card h3 {
            color: #94a3b8;
            margin-top: 0;
        }

        .value {
            font-size: 30px;
            font-weight: bold;
            color: #38bdf8;
            overflow-wrap: anywhere;
        }

        .details {
            color: #cbd5e1;
            margin-top: 12px;
        }

        .service-card h3 {
            margin-top: 0;
            color: #e2e8f0;
        }

        .service-description {
            color: #94a3b8;
            font-size: 14px;
            min-height: 35px;
        }

        .service-output {
            color: #cbd5e1;
            font-size: 12px;
            margin-top: 12px;
            overflow-wrap: anywhere;
        }

        .service-status {
            display: inline-block;
            padding: 7px 12px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: bold;
            margin-top: 12px;
        }

        .status-ok {
            background: #064e3b;
            color: #6ee7b7;
        }

        .status-warning {
            background: #713f12;
            color: #fde68a;
        }

        .status-critical,
        .status-down,
        .status-unreachable,
        .status-error,
        .status-permission-denied,
        .status-file-not-found {
            background: #7f1d1d;
            color: #fecaca;
        }

        .status-unknown {
            background: #334155;
            color: #cbd5e1;
        }

        button {
            margin-top: 25px;
            padding: 13px 22px;
            background: #0284c7;
            color: white;
            border: none;
            border-radius: 7px;
            cursor: pointer;
            font-size: 15px;
        }

        button:hover {
            background: #0369a1;
        }

        footer {
            color: #64748b;
            margin-top: 35px;
        }

        @media (max-width: 600px) {

            .container {
                padding: 18px;
            }

            header {
                padding: 22px;
            }

        }

    </style>

</head>

<body>

<header>

    <h1>InfraPilot</h1>

    <div class="subtitle">
        Infrastructure Provisioning & Monitoring Dashboard
    </div>

</header>

<div class="container">

    <div class="status">
        ● InfraPilot Dashboard: ONLINE
    </div>

    <h2>System Overview</h2>

    <div class="grid">

        <div class="card">
            <h3>CPU Usage</h3>
            <div class="value" id="cpu">Loading...</div>
            <div class="details">Processor utilization</div>
        </div>

        <div class="card">
            <h3>Memory Usage</h3>
            <div class="value" id="memory">Loading...</div>
            <div class="details" id="memory-detail"></div>
        </div>

        <div class="card">
            <h3>Disk Usage</h3>
            <div class="value" id="disk">Loading...</div>
            <div class="details" id="disk-detail"></div>
        </div>

        <div class="card">
            <h3>System Host</h3>
            <div class="value" id="hostname">Loading...</div>
            <div class="details" id="os"></div>
        </div>

    </div>

    <h2 style="margin-top: 40px;">
        Infrastructure Services
    </h2>

    <div class="grid" id="services">

        <div class="card">
            Loading service information...
        </div>

    </div>

    <button onclick="loadDashboard()">
        Refresh Dashboard
    </button>

    <footer>
        InfraPilot | Live Monitoring |
        Updated: <span id="updated">Waiting...</span>
    </footer>

</div>

<script>

// ==========================================
// LOAD SYSTEM METRICS
// ==========================================

async function loadMetrics() {

    const response = await fetch("/api/health");

    if (!response.ok) {
        throw new Error("Health API request failed");
    }

    const data = await response.json();

    document.getElementById("cpu").textContent =
        data.cpu_percent + "%";

    document.getElementById("memory").textContent =
        data.memory.percent + "%";

    document.getElementById("memory-detail").textContent =
        data.memory.used_gb + " GB used";

    document.getElementById("disk").textContent =
        data.disk.percent + "%";

    document.getElementById("disk-detail").textContent =
        data.disk.free_gb + " GB free";

    document.getElementById("hostname").textContent =
        data.hostname;

    document.getElementById("os").textContent =
        data.operating_system;

    document.getElementById("updated").textContent =
        data.timestamp;
}


// ==========================================
// LOAD INFRASTRUCTURE SERVICES
// ==========================================

async function loadServices() {

    const response = await fetch("/api/services");

    if (!response.ok) {
        throw new Error("Services API request failed");
    }

    const data = await response.json();

    const container = document.getElementById("services");

    container.replaceChildren();

    data.services.forEach(service => {

        const card = document.createElement("div");
        card.className = "service-card";

        const heading = document.createElement("h3");
        heading.textContent = service.name;

        const description = document.createElement("div");
        description.className = "service-description";
        description.textContent = service.description;

        const status = document.createElement("span");
        status.className = "service-status";

        const statusKey = service.status
            .toLowerCase()
            .replaceAll(" ", "-");

        status.classList.add("status-" + statusKey);
        status.textContent = service.status;

        const output = document.createElement("div");
        output.className = "service-output";
        output.textContent = service.output || "";

        card.appendChild(heading);
        card.appendChild(description);
        card.appendChild(status);
        card.appendChild(output);

        container.appendChild(card);

    });

}


// ==========================================
// LOAD COMPLETE DASHBOARD
// ==========================================

async function loadDashboard() {

    try {

        await Promise.all([
            loadMetrics(),
            loadServices()
        ]);

    } catch (error) {

        document.getElementById("updated").textContent =
            "Unable to fetch monitoring data";

        console.error(error);

    }

}


// Initial load

loadDashboard();


// Refresh every five seconds

setInterval(loadDashboard, 5000);

</script>

</body>

</html>

"""


# ==========================================
# DASHBOARD ROUTE
# ==========================================

@app.route("/")
def dashboard():

    return render_template_string(DASHBOARD_HTML)


# ==========================================
# SYSTEM HEALTH API
# ==========================================

@app.route("/api/health")
def health():

    memory = psutil.virtual_memory()

    # Root filesystem works on both Linux and Windows
    disk = psutil.disk_usage(os.path.abspath(os.sep))

    cpu = psutil.cpu_percent(interval=0.2)

    return jsonify({

        "status": "online",

        "hostname": socket.gethostname(),

        "operating_system": platform.system(),

        "cpu_percent": cpu,

        "memory": {

            "percent": memory.percent,

            "used_gb": round(
                memory.used / (1024 ** 3), 2
            )

        },

        "disk": {

            "percent": disk.percent,

            "free_gb": round(
                disk.free / (1024 ** 3), 2
            )

        },

        "timestamp": datetime.now().strftime("%H:%M:%S")

    })


# ==========================================
# NAGIOS API
# ==========================================

@app.route("/api/nagios")
def nagios():

    return jsonify(read_nagios_status())


# ==========================================
# INFRASTRUCTURE SERVICES API
# ==========================================

@app.route("/api/services")
def services():

    nagios = read_nagios_status()

    return jsonify({

        "project": "InfraPilot",

        "services": [

            {
                "name": "Flask Dashboard",
                "status": "ONLINE",
                "description": "Infrastructure monitoring dashboard",
                "output": "Flask application is running"
            },

            {
                "name": "Health API",
                "status": "ONLINE",
                "description": "Collects live system metrics",
                "output": "CPU, memory and disk metrics available"
            },

            {
                "name": "Web Server",
                "status": nagios["host"]["status"],
                "description": "AWS EC2 Web Server monitored by Nagios",
                "output": nagios["host"]["output"]
            },

            {
                "name": "Apache HTTP Service",
                "status": nagios["apache"]["status"],
                "description": "Apache service monitored by Nagios",
                "output": nagios["apache"]["output"]
            },

            {
                "name": "Nagios Monitoring",
                "status": nagios["monitoring"],
                "description": "Reads live Nagios monitoring status",
                "output": "Source: " + NAGIOS_STATUS_FILE
            }

        ],

        "timestamp": datetime.now().strftime("%H:%M:%S")

    })


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
