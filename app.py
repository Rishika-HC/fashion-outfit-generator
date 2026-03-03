from flask import Flask, render_template, request, jsonify
import random
import pyttsx3
import os
import time
import requests

app = Flask(__name__)

CLIPDROP_API_KEY = "YOUR_API_KEY"

# -----------------------------
# Outfit Dataset
# -----------------------------
outfits = {

"casual": {
"men": {
"tops": ["t-shirt", "polo shirt", "hoodie", "casual shirt"],
"bottoms": ["jeans", "chinos", "shorts"],
"footwear": ["sneakers", "loafers"],
"accessories": ["watch", "cap", "sunglasses"]
},
"women": {
"tops": ["blouse", "crop top", "t-shirt", "tank top"],
"bottoms": ["jeans", "skirt", "leggings"],
"footwear": ["flats", "sneakers"],
"accessories": ["earrings", "bracelet", "hat"]
}
},

"college": {
"men": {
"tops": ["graphic t-shirt", "hoodie", "denim jacket"],
"bottoms": ["jeans", "cargo pants"],
"footwear": ["sneakers"],
"accessories": ["backpack", "watch"]
},
"women": {
"tops": ["oversized t-shirt", "hoodie", "crop top"],
"bottoms": ["jeans", "shorts"],
"footwear": ["sneakers"],
"accessories": ["backpack", "earrings"]
}
},

"office": {
"men": {
"tops": ["formal shirt", "blazer"],
"bottoms": ["trousers"],
"footwear": ["oxfords"],
"accessories": ["belt", "watch"]
},
"women": {
"tops": ["blouse", "blazer"],
"bottoms": ["trousers", "pencil skirt"],
"footwear": ["heels", "flats"],
"accessories": ["necklace", "watch"]
}
},

"gym": {
"men": {
"tops": ["tank top", "sports t-shirt"],
"bottoms": ["track pants", "shorts"],
"footwear": ["running shoes"],
"accessories": ["fitness band"]
},
"women": {
"tops": ["sports bra", "tank top"],
"bottoms": ["leggings", "shorts"],
"footwear": ["running shoes"],
"accessories": ["headband"]
}
},

"party": {
"men": {
"tops": ["blazer", "dress shirt"],
"bottoms": ["jeans", "dress pants"],
"footwear": ["boots"],
"accessories": ["watch"]
},
"women": {
"tops": ["cocktail dress", "silk top"],
"bottoms": ["skirt"],
"footwear": ["heels"],
"accessories": ["clutch"]
}
},

"date": {
"men": {
"tops": ["turtleneck", "dress shirt"],
"bottoms": ["jeans", "chinos"],
"footwear": ["boots"],
"accessories": ["watch"]
},
"women": {
"tops": ["dress", "off-shoulder top"],
"bottoms": ["skirt"],
"footwear": ["heels"],
"accessories": ["necklace"]
}
},

"beach": {
"men": {
"tops": ["tank top", "linen shirt"],
"bottoms": ["shorts"],
"footwear": ["flip-flops"],
"accessories": ["sunglasses"]
},
"women": {
"tops": ["bikini top", "tunic"],
"bottoms": ["shorts", "maxi skirt"],
"footwear": ["sandals"],
"accessories": ["hat"]
}
},

"travel": {
"men": {
"tops": ["hoodie", "jacket"],
"bottoms": ["cargo pants"],
"footwear": ["sneakers"],
"accessories": ["backpack"]
},
"women": {
"tops": ["hoodie", "jacket"],
"bottoms": ["leggings"],
"footwear": ["sneakers"],
"accessories": ["backpack"]
}
},

"festival": {
"men": {
"tops": ["kurta", "ethnic jacket"],
"bottoms": ["churidar"],
"footwear": ["mojris"],
"accessories": ["bracelet"]
},
"women": {
"tops": ["kurti", "blouse"],
"bottoms": ["lehenga", "palazzo"],
"footwear": ["heels"],
"accessories": ["bangles"]
}
}

}

# -----------------------------
# Outfit Generator
# -----------------------------
def generate_outfit(occasion, gender):

    data = outfits[occasion][gender]

    top = random.choice(data["tops"])
    bottom = random.choice(data["bottoms"])
    footwear = random.choice(data["footwear"])
    accessory = random.choice(data["accessories"])

    return f"{gender} wearing {top} with {bottom}, {footwear} and {accessory}"

# -----------------------------
# Voice
# -----------------------------
def text_to_speech(text):

    engine = pyttsx3.init()

    filename = f"voice_{int(time.time())}.mp3"
    path = os.path.join("static", filename)

    engine.save_to_file(text, path)
    engine.runAndWait()

    return f"/static/{filename}"

# -----------------------------
# Image generation
# -----------------------------
def generate_image(prompt):

    response = requests.post(
        "https://clipdrop-api.co/text-to-image/v1",
        headers={"x-api-key": CLIPDROP_API_KEY},
        files={'prompt': (None, prompt)}
    )

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)

    filename = f"outfit_{int(time.time())}.png"
    filepath = os.path.join("static", filename)

    if response.status_code == 200:
        with open(filepath, "wb") as f:
            f.write(response.content)
        return f"/static/{filename}"
    else:
        return None
@app.route("/")
def home():
    return render_template("index.html", occasions=list(outfits.keys()))

@app.route("/generate", methods=["POST"])
def generate():

    data = request.json
    occasion = data["occasion"]
    gender = data["gender"]

    suggestion = generate_outfit(occasion, gender)

    audio = text_to_speech(suggestion)

    image = generate_image(f"fashion photography of {suggestion}")

    return jsonify({
        "suggestion": suggestion,
        "audio": audio,
        "image": image
    })

if __name__ == "__main__":
    app.run(debug=True)