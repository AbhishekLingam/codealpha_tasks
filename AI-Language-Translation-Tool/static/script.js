
const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");
const sourceLanguage = document.getElementById("sourceLanguage");
const targetLanguage = document.getElementById("targetLanguage");
const translateBtn = document.getElementById("translateBtn");
const clearBtn = document.getElementById("clearBtn");

translateBtn.addEventListener("click", async function () {

    const text = inputText.value.trim();

    if (text === "") {
        alert("Please enter text to translate.");
        return;
    }

    if (sourceLanguage.value === targetLanguage.value) {
        outputText.value = text;
        return;
    }

    outputText.value = "Translating...";
    translateBtn.disabled = true;
    clearBtn.disabled = true;

    try {
        const response = await fetch("/translate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: text,
                source: sourceLanguage.value,
                target: targetLanguage.value
            })
        });

        const data = await response.json();

        if (response.ok) {
            outputText.value = data.translation;
        } else {
            outputText.value = data.error || "Translation failed.";
        }

    } catch (error) {
        outputText.value = "Unable to connect to the server.";
    } finally {
        translateBtn.disabled = false;
        clearBtn.disabled = false;
    }
});

clearBtn.addEventListener("click", function () {
    inputText.value = "";
    outputText.value = "";
    inputText.focus();
});
