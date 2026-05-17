from pyscript import document
import numpy as np

attendance = {
    "Monday": 0,
    "Tuesday": 0,
    "Wednesday": 0,
    "Thursday": 0,
    "Friday": 0
}

def displaying(e):
    day = document.getElementById("dayOfTheWeek").value
    absence = int(document.getElementById("absences").value or 0)

    # overwrite (no duplicates)
    attendance[day] = absence

    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    values = [attendance[d] for d in order]

    # update text
    document.getElementById("output").innerText = f"{day}: {absence} absences"

    update_chart(order, values)


def update_chart(labels, data):
    js_labels = labels
    js_data = data

    js_code = f"""
    const ctx = document.getElementById('chart');

    if (window.myChart) {{
        window.myChart.destroy();
    }}

    window.myChart = new Chart(ctx, {{
        type: 'line',
        data: {{
            labels: {js_labels},
            datasets: [{{
                label: 'Absences',
                data: {js_data},
                borderColor: '#00d4ff',
                backgroundColor: 'rgba(0,212,255,0.2)',
                tension: 0.3,
                pointBackgroundColor: '#ffffff'
            }}]
        }},
        options: {{
            responsive: true,
            maintainAspectRatio: false,
            scales: {{
                x: {{ ticks: {{ color: 'white' }} }},
                y: {{ ticks: {{ color: 'white' }} }}
            }},
            plugins: {{
                legend: {{
                    labels: {{ color: 'white' }}
                }}
            }}
        }}
    }});
    """

    from js import eval
    eval(js_code)