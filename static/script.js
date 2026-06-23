async function shortenURL() {

    const url = document.getElementById("urlInput").value;
    const alias = document.getElementById("aliasInput").value;

    const response = await fetch(
        "/shorten",
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                original_url: url,
                custom_code: alias || null
            })
        }
    );

    const data = await response.json();   // ← ADD THIS

    document.getElementById("result").innerHTML = `

    <p>Short URL:</p>

    <a href="${data.short_url}" target="_blank">
    ${data.short_url}
    </a>

    <br><br>

    <button onclick="copyURL('${data.short_url}')">
    Copy
    </button>

    <br><br>

    <a href="/stats-page/${data.short_url.split("/").pop()}">
        <button>
            View Statistics
        </button>
    </a>

    `;
}

function copyURL(url) {
    navigator.clipboard.writeText(url);
    alert("Copied!");
}