import os
import re

# 1. Folder mein 'Ab' photo ka exact filename dhoondhna
ab_file = next((f for f in os.listdir('.') if f.lower().startswith('ab.')), "Ab.jpeg")

with open("index.html", "r", encoding="utf-8") as file:
    html = file.read()

# 2. Milestone section mein '30 Dec 2026' ko '30 Nov 2026' karna
html = html.replace(">30 Dec 2026</span>", ">30 Nov 2026</span>", 1)

# 3. Evening Celebrations mein 'Royal Gala Dinner' ko 'Royal Gala Dinner & Dance' karna
html = html.replace(">Royal Gala Dinner</p>", ">Royal Gala Dinner &amp; Dance</p>", 1)

# 4. Wedding & Varmala card mein 'Ab.jpeg' lagana (chahe pehle koi bhi photo lagi ho)
html = re.sub(
    r'<!-- Photo 1:.*?-->\s*<div class="gallery-item[^"]*"[^>]*onclick="openLightbox\([^)]+\)"[^>]*>.*?<p class="font-cinzel[^"]*">Wedding &amp; Varmala</p>\s*<p class="font-cormorant[^"]*">A Timeless Bond</p>\s*</div>\s*</div>',
    f'''<!-- Photo 1: {ab_file} -->
          <div class="gallery-item group royal-plaque rounded-2xl p-3 flex flex-col justify-between cursor-pointer" data-category="wedding"
            onclick="openLightbox('{ab_file}', 'Wedding & Varmala • A Timeless Bond')">
            <div class="overflow-hidden rounded-xl bg-[#FAF0DE] aspect-[4/3]">
              <img src="{ab_file}" alt="Vinita and Piyush Nigam Wedding Ceremony"
                class="w-full h-full object-cover object-top group-hover:scale-105 transition duration-500" />
            </div>
            <div class="pt-3 pb-1 text-center">
              <p class="font-cinzel text-[9px] tracking-[0.2em] text-[#9E7324] font-bold uppercase">Wedding &amp; Varmala</p>
              <p class="font-cormorant text-lg font-bold text-[#1E1812]">A Timeless Bond</p>
            </div>
          </div>''',
    html,
    count=1,
    flags=re.DOTALL
)

# 5. Agar Photo 5 (B.jpeg) abhi tak add nahi hua hai, toh Photo 4 ke baad add karna
if "<!-- Photo 5: B.jpeg -->" not in html:
    old_photo4_end = """            <div class="pt-3 pb-1 text-center">
              <p class="font-cinzel text-[9px] tracking-[0.2em] text-[#9E7324] font-bold uppercase">Family Photographs</p>
              <p class="font-cormorant text-lg font-bold text-[#1E1812]">Celebrations &amp; Joy</p>
            </div>
          </div>
        </div>"""

    new_photo4_and_5 = """            <div class="pt-3 pb-1 text-center">
              <p class="font-cinzel text-[9px] tracking-[0.2em] text-[#9E7324] font-bold uppercase">Family Photographs</p>
              <p class="font-cormorant text-lg font-bold text-[#1E1812]">Celebrations &amp; Joy</p>
            </div>
          </div>

          <!-- Photo 5: B.jpeg -->
          <div class="gallery-item group royal-plaque rounded-2xl p-3 flex flex-col justify-between cursor-pointer sm:col-span-2 sm:max-w-md sm:mx-auto w-full" data-category="special recent"
            onclick="openLightbox('B.jpeg', 'Recreating Timeless Moments • 25 Years Later')">
            <div class="overflow-hidden rounded-xl bg-[#FAF0DE] aspect-[4/3]">
              <img src="B.jpeg" alt="Vinita and Piyush Nigam Recreating Garland Moment"
                class="w-full h-full object-cover object-top group-hover:scale-105 transition duration-500" />
            </div>
            <div class="pt-3 pb-1 text-center">
              <p class="font-cinzel text-[9px] tracking-[0.2em] text-[#9E7324] font-bold uppercase">Special Memories</p>
              <p class="font-cormorant text-lg font-bold text-[#1E1812]">Recreating Timeless Moments</p>
            </div>
          </div>
        </div>"""
    html = html.replace(old_photo4_end, new_photo4_and_5, 1)

# 6. Our Messages mein se shuru ke 3 cards hatakar sirf last wala rakhna
old_messages = re.compile(
    r'<div class="grid grid-cols-1 sm:grid-cols-2 gap-4">.*?</div>\s*</div>\s*<!-- Guest Blessings Box',
    re.DOTALL
)
new_messages = """<div class="max-w-xl mx-auto text-center">
          <div class="royal-plaque rounded-2xl p-6 sm:p-8">
            <p class="font-cinzel text-[10px] tracking-[0.22em] text-[#9E7324] font-bold uppercase">Warmest Regards</p>
            <h3 class="font-cormorant text-2xl sm:text-3xl font-bold text-[#1E1812] mt-1">Best Wishes for the Celebration</h3>
            <p class="font-cormorant text-lg sm:text-xl text-[#56493B] mt-3 leading-relaxed">
              “We eagerly await your presence on 30th December at Samrat Banquet to share an unforgettable evening of joy and celebration.”
            </p>
          </div>
        </div>

        <!-- Guest Blessings Box"""
html = old_messages.sub(new_messages, html, count=1)

with open("index.html", "w", encoding="utf-8") as file:
    file.write(html)

print(f"Done! '{ab_file}' lag gayi aur 'Royal Gala Dinner & Dance' update ho gaya.")