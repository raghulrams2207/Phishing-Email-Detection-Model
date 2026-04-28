async function analyze() {
    let text = document.getElementById("inputText").value;

    if (text.trim() === "") {
        alert("Please enter email content");
        return;
    }

    try {
        let response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text: text })
        });

        let data = await response.json();

        document.getElementById("result").innerText = data.result;

    } catch (error) {
        console.error("Error:", error);
        alert("Something went wrong");
    }
}