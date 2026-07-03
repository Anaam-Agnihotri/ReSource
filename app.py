from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')
    
waste_advice = {
    "rice": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
    "bread": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
    "roti": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
    "chapati": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
    "dal": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
    "curry": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
    "milk": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
    "paneer": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
    "sabzi": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
    "leftover food": {"advice": "This still looks consumable! Consider donating it to someone in need or feeding it to stray animals nearby.", "icon": "🍚"},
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
    waste_item = request.form['waste_item'].lower()
    
    matched_key = None
    for key in waste_advice:
        if key in waste_item:
            matched_key = key
            break
    
    if matched_key:
        advice  = waste_advice[matched_key]["advice"]
        icon = waste_advice[matched_key]["icon"]
    else:
        advice = "We don't have specific advice for this item yet, but as a general rule: if it's organic and no longer edible, composting is usually a safe bet."
        icon = "❓"
        
    return render_template('result.html',waste_item=waste_item, advice=advice, icon=icon)

if __name__ == '__main__':
    app.run(debug=True)
