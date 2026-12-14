async function generateResult() {
    const material = document.getElementById("material").value;
    const task = document.getElementById("task").value;
    const result = document.getElementById("result");

    if (material.trim() === "") {
        result.textContent = "Please enter your study material.";
        return;
    }

    result.textContent = "Generating...";

    try {
        const response = await fetch("/api/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                material: material,
                task: task
            })
        });

        const data = await response.json();
        result.textContent = data.result;

    } catch (error) {
        result.textContent = "Something went wrong. Please try again.";
        console.error(error);
    }
}

