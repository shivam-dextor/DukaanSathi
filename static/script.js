function startListening() {

    const recognition = new (
        window.SpeechRecognition ||
        window.webkitSpeechRecognition
    )();

    recognition.lang = "hi-IN";
    recognition.continuous = false;
    recognition.interimResults = false;

    const result = document.getElementById("voiceResult");

    recognition.onstart = function () {
        result.innerText = "🎤 Sun raha hoon...";
    };

    recognition.onresult = function (event) {

    const command = event.results[0][0].transcript.toLowerCase();
    console.log("Voice Command:", command);

    result.innerText = "Aapne kaha: " + command;

    if (
    command.includes("कितने प्रोडक्ट") ||
    command.includes("कितना सामान")
) {
    fetch("/api/total-products")
        .then(response => response.json())
        .then(data => {

            const message = `आपकी दुकान में ${data.total_products} प्रोडक्ट हैं।`;

            result.innerText = message;

            const speech = new SpeechSynthesisUtterance(message);
            speech.lang = "hi-IN";

            window.speechSynthesis.speak(speech);
        });
     }else if (
    command.includes("कुल बिक्री") ||
    command.includes("टोटल सेल") ||
    command.includes("कितनी बिक्री")
) {
    fetch("/api/total-sales")
        .then(response => response.json())
        .then(data => {

            const message = `आपकी दुकान की कुल बिक्री ${data.total_sales} रुपये हुई है।`;

            result.innerText = message;

            const speech = new SpeechSynthesisUtterance(message);
            speech.lang = "hi-IN";

            window.speechSynthesis.speak(speech);
        });
    }else if (
    command.includes("उधार") ||
    command.includes("उधर") ||
    command.includes("कितना बाकी")

) {
    fetch("/api/total-udhaar")
        .then(response => response.json())
        .then(data => {

            const message = `आपकी दुकान पर ${data.total_udhaar} रुपये उधार बाकी है।`;

            result.innerText = message;

            const speech = new SpeechSynthesisUtterance(message);
            speech.lang = "hi-IN";

            window.speechSynthesis.speak(speech);
        });
}else if (
    command.includes("जोड़ दो") ||
    command.includes("ऐड करो") ||
    command.includes("जोड़ना है")
) {
    const priceMatch = command.match(/कीमत.*?(\d+)/);
    const quantityMatch = command.match(/मात्रा?\s*(?:आईएस\s*)?(\d+)/);

    if (!priceMatch || !quantityMatch) {
        result.innerText = "कीमत और मात्रा भी बताइए।";
        return;
    }

    const price = Number(priceMatch[1]);
    const quantity = Number(quantityMatch[1]);

    const name = command
    .split("कीमत")[0]
    .replace(/जोड़ दो|ऐड करो|जोड़ना है/g, "")
    .trim();

    fetch("/api/add-product", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name: name,
            price: price,
            quantity: quantity
        })
    })
    .then(response => response.json())
    .then(data => {
        result.innerText = data.message;

        if (data.success) {
            location.reload();
        }
    });
}else if (
    command.includes("का स्टॉक") ||
    command.includes("की कीमत") ||
    command.includes("है क्या") ||
    command.includes("कितना सामान")
) {
    let productName = command
    .replace(/[?!.,]/g, "")
    .replace("का स्टॉक कितना है", "")
    .replace("का स्टॉक", "")
    .replace("की कीमत क्या है", "")
    .replace("की कीमत", "")
    .replace("की", "")
    .replace("है क्या", "")
    .replace("क्या है", "")
    .replace("कितना सामान", "")
    .trim();

const productMap = {
    "बनाना": "banana",
    "चावल": "rice",
    "राइस": "rice",
    "चीनी": "sugar",
    "दूध": "milk"
};

productName = productMap[productName] || productName;
console.log("Recognized command:", command);
console.log("Product name:", productName);    

    fetch(`/api/search-product?name=${encodeURIComponent(productName)}`)
        .then(response => response.json())
        .then(data => {
            let message;

            if (data.found && data.quantity > 0) {
                message = `${data.name} उपलब्ध है। कीमत ${data.price} रुपये है और स्टॉक में ${data.quantity} यूनिट हैं।`;
            } 
            else if (data.found) {
                message = `${data.name} का स्टॉक खत्म हो गया है।`;
            } 
            else {
                message = "माफ कीजिए, यह प्रोडक्ट नहीं मिला।";
            }

            result.innerText = message;

            const speech = new SpeechSynthesisUtterance(message);
            speech.lang = "hi-IN";
            window.speechSynthesis.speak(speech);
        });
}  
    else if (
        command.includes("प्रोडक्ट") ||
        command.includes("सामान") ||
        command.includes("इन्वेंटरी")
    ) {
        const inventory = document.getElementById("inventory");

        if (inventory) {
            inventory.scrollIntoView({
        behavior: "smooth"
    });

    result.innerText = "✅ Inventory section open ho gaya!";
}
    }else if (
    command.includes("डैशबोर्ड") ||
    command.includes("होम")
) {
    const dashboard = document.getElementById("dashboard");
    console.log("Dashboard element:", dashboard);

    if (dashboard) {
        dashboard.scrollIntoView({
            behavior: "smooth"
        });

        result.innerText = "✅ Dashboard open ho gaya!";
    }
}else if (
    command.includes("ग्राहक") ||
    command.includes("कस्टमर")
) {
    const customers = document.getElementById("customers");

    if (customers) {
        customers.scrollIntoView({
            behavior: "smooth"
        });

        result.innerText = "✅ Customers section open ho gaya!";
    }
}else if (
    command.includes("बिक्री") ||
    command.includes("सेल") ||
    command.includes("सेल्स")
) {
    const sales = document.getElementById("sales");

    if (sales) {
        sales.scrollIntoView({
            behavior: "smooth"
        });

        result.innerText = "✅ Sales section open ho gaya!";
    }
}
};

    recognition.onerror = function (event) {
        result.innerText = "Error: " + event.error;
    };

    recognition.start();
}
// Add Udhaar without page reload
const udhaarForm = document.getElementById("udhaarForm");

if (udhaarForm) {
    udhaarForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const formData = new FormData(udhaarForm);

        try {
            const response = await fetch(udhaarForm.action, {
                method: "POST",
                body: formData
            });

            const data = await response.json();

            if (!response.ok || !data.success) {
                console.error(data.message);
                return;
            }

            // Update dashboard total
            document.getElementById("totalUdhaar").innerText =
                "₹" + data.total_udhaar;

            // Update selected customer's row
            const row = document.querySelector(
                `#customerTable tr[data-customer-id="${data.customer_id}"]`
            );

            if (row) {
                row.querySelector(".customer-udhaar").innerText =
                    "₹" + data.customer_udhaar;
            }

            udhaarForm.reset();

        } catch (error) {
            console.error("Error adding udhaar:", error);
        }
    });
}

// Receive Udhaar without page reload
const payUdhaarForm = document.getElementById("payUdhaarForm");

if (payUdhaarForm) {
    payUdhaarForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const formData = new FormData(payUdhaarForm);

        try {
            const response = await fetch(payUdhaarForm.action, {
                method: "POST",
                body: formData
            });

            const data = await response.json();

            if (!response.ok || !data.success) {
                console.error(data.message);
                return;
            }

            // Update dashboard total
            document.getElementById("totalUdhaar").innerText =
                "₹" + data.total_udhaar;

            // Update customer's pending udhaar
            const row = document.querySelector(
                `#customerTable tr[data-customer-id="${data.customer_id}"]`
            );

            if (row) {
                row.querySelector(".customer-udhaar").innerText =
                    "₹" + data.customer_udhaar;
            }

            payUdhaarForm.reset();

        } catch (error) {
            console.error("Error receiving payment:", error);
        }
    });
}