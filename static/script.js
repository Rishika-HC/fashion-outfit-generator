async function generate() {

    const result = document.getElementById("result");
    const image = document.getElementById("image");
    const audio = document.getElementById("audio");

    // Reset UI
    result.innerText = "Generating AI outfit...";
    image.style.display = "none";
    image.src = "";
    audio.src = "";

    const occasion = document.getElementById("occasion").value;
    const gender = document.getElementById("gender").value;

    try {

        const response = await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                occasion: occasion,
                gender: gender
            })
        });

        if (!response.ok) {
            throw new Error("Server error");
        }

        const data = await response.json();

        // Show suggestion text
        result.innerText = data.suggestion;

        // Show image if generated
        if (data.image) {
            image.src = data.image + "?t=" + new Date().getTime(); // prevent caching
            image.style.display = "block";
        } else {
            result.innerText += "\n\n⚠️ Image generation failed.";
        }

        // Play audio if available
        if (data.audio) {
            audio.src = data.audio + "?t=" + new Date().getTime();
            audio.load();
        }

    } catch (error) {
        console.error("Error:", error);
        result.innerText = "❌ Something went wrong. Check server logs.";
    }
}