from flask import Flask, render_template, request
import re
from ai import suggest

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')
    
waste_advice = {
    "rice": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "bread": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "roti": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "chapati": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "dal": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "curry": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "milk": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "paneer": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "sabzi": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "leftover food": {"advice": "If it is still fresh, share it with someone in need. If it smells off or has mould, do not eat or donate it.", "icon": "🍚"},
    "banana peel": {"advice": "Great candidate for composting. Mix with dry leaves or soil in a compost bin — in a few weeks it'll become nutrient-rich fertilizer.", "icon": "🌱"},
    "vegetable peels": {"advice": "Great candidate for composting. Mix with dry leaves or soil in a compost bin — in a few weeks it'll become nutrient-rich fertilizer.", "icon": "🌱"},
    "eggshells": {"advice": "Great candidate for composting. Crush them up and mix into your compost bin — they add calcium to the soil.", "icon": "🌱"},
    "tea leaves": {"advice": "Great candidate for composting. Sprinkle directly into a compost bin or around plants as a natural fertilizer.", "icon": "🌱"},
    "coffee grounds": {"advice": "Great candidate for composting. Mix into compost or sprinkle around plants — coffee grounds improve soil quality.", "icon": "🌱"},
    "fruit peels": {"advice": "Great candidate for composting. Mix with dry leaves or soil in a compost bin.", "icon": "🌱"},
    "plastic bottle": {"advice": "Plastic doesn't decompose easily but can be processed into fuel. Look for a local plastic recycling facility or a plant that accepts plastic for diesel conversion.", "icon": "♻️"},
    "plastic bag": {"advice": "Avoid single-use plastic bags where possible. These can be dropped at plastic recycling collection points.", "icon": "♻️"},
    "plastic wrapper": {"advice": "Collect plastic wrappers separately and drop them at a local recycling facility.", "icon": "♻️"},
    "plastic container": {"advice": "Rinse and drop at a plastic recycling facility. Many containers can be repurposed for storage before recycling.", "icon": "♻️"},
    "polythene": {"advice": "Polythene is recyclable. Look for a local collection point or recycling facility that accepts it.", "icon": "♻️"},
    "cardboard": {"advice": "Can be composted or reused for packing and crafts. Drop at a paper recycling center if available nearby.", "icon": "📦"},
    "paper": {"advice": "Recycle at a paper recycling center or reuse for wrapping, notes, or crafts before discarding.", "icon": "📦"},
    "newspaper": {"advice": "Newspaper can be recycled, used for composting as a dry layer, or repurposed for wrapping.", "icon": "📦"},
    "cotton cloth": {"advice": "Old cotton cloth can be repurposed as cleaning rags, donated, or composted since it's biodegradable.", "icon": "📦"},
    "wood": {"advice": "Wood is biodegradable. Small pieces can go into a compost bin. Larger pieces can be repurposed or given to someone who needs firewood.", "icon": "📦"},
}

@app.route('/result', methods=['POST'])
def result():
    waste_item = request.form['waste_item'].strip().lower()

    match = None
    for key in waste_advice:
        if re.search(rf"\b{key}s?\b", waste_item):
            match = waste_advice[key]
            break

    advice = suggest(waste_item)
    icon = match["icon"] if match else "♻"

    if not advice:
        if match:
            advice = match["advice"]
        else:
            advice = "No specific advice for this item yet. Check with a local recycling centre."

    return render_template('result.html', waste_item=waste_item, advice=advice, icon=icon)

if __name__ == '__main__':
    app.run(debug=True)
