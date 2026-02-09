import json
import os
from pathlib import Path

# Load political parties data
with open('data/political-parties.json', 'r', encoding='utf-8') as f:
    parties_data = json.load(f)

# Get list of party images
parties_folder = Path('parties')
image_files = [f.name for f in parties_folder.iterdir() if f.is_file() and f.suffix.lower() in ['.jpg', '.jpeg', '.png', '.webp']]

# Create mapping dictionary for matching
# Key words from image filenames mapped to their files
image_mapping = {}
for img in image_files:
    # Normalize filename for matching
    name_lower = img.lower().replace('.jpg', '').replace('.jpeg', '').replace('.png', '').replace('.webp', '')
    name_lower = name_lower.replace(' - copy', '').replace('_', ' ').replace('-', ' ').strip()
    image_mapping[name_lower] = img

# Manual mappings for specific matches
manual_mappings = {
    "People's Liberation Party": "plpkenya_logo_.png",
    "The National Vision Party": "national vision party.jpg",
    "Labour Party of Kenya": "labour party of kenya.jpg",
    "Devolution Empowerment Party": "devolution empowerment part.jpg",
    "Kenya National Congress": "kenya national congress part.png",
    "Mazingira Green Party": "mazingira green party of kenya.jpg",
    "Kenya Moja Movement Party": "kenya moja movement party.webp",
    "Wiper Patriotic Front": "wiper patriotic party front.png",
    "Democratic Party of Kenya": "democratic party of kenya.png",
    "Party of National Unity": "party of national unity.png",
    "United Democratic Alliance": "united democratic alliance party.png",
    "Agano National Party": "agano national party.jpg",
    "Kenya Social Congress": "kenya social congress party.png",
    "Orange Democratic Movement": "orange democratic movement.jpg",
    "People's Party of Kenya": "peoples party of kenya.jpg",
    "Forum for Restoration of Democracy-Kenya": "forum for restoration of democracy kenya.png",
    "Progressive Party of Kenya": "progressive party of kenya.png",
    "Jubilee Party": "jubilee party.png",
    "Maendeleo Democratic Party": "maendeleo democratic party.jpg",
    "National Rainbow Coalition": "national rainbow qualition party.jpg",
    "Kenya African Democratic Union-Asili": "kadu-asili-kenya-party-political-mombasa-kilifi.jpeg",
    "Kenya Patriots Party": "kenya patriots party-ORPP.jpg",
    "Communist Party of Kenya": "communist party of kenya.jpg",
    "Kenya African National Union": "Kenya-African-National-Union.jpg",
    "Safina Party": "safina  party.jpg",
    "Chama Cha Uzalendo": "chama cha uzalendo.jpg",
    "National Agenda Party of Kenya": "national agenda party of kenya.jpg",
    "People's Empowerment Party": "peoples empowernment party.jpg",
    "Peoples Democratic Party": "peoples democratic party.png",
    "The New Democrats": "the new democrats party.jpg",
    "United Democratic Movement": "united democratic movement.png",
    "Shirikisho Party of Kenya": "shirikisho party.png",
    "Party of Democratic Unity": "party of democatic unity.png",
    "Umoja Maendeleo Party": "umoja maendeleo party.png",
    "United Party of Independent Alliance": "united party of independent alliance.png",
    "Farmers Party": "farmers party.jpg",
    "Economic Freedom Party": "economic freedom party.png",
    "Federal Party of Kenya": "federal party of kenya.jpg",
    "Muungano Party": "muungano party.jpg",
    "The National Party": "the national party.png",
    "Chama Cha Mashinani": "chama cha mashinani party.jpg",
    "Alliance for Change": "alliance for change party.png",
    "Forum For Republican Democracy - Asili": "forum for republican democracy.jpg",
    "Republican Liberty Party": "republican liberty party.webp",
    "Roots Party of Kenya": "roots party of kenya.jpg",
    "Vibrant Democracy Party": "vibrant democratic party.jpg",
    "Ubuntu People's Forum": "ubuntu peoples forum.png",
    "Devolution Party of Kenya": "devolution party of kenya.png",
    "United Democratic Party": "united democratic party.jpg",
    "Kenya Reform Party": "kenya reform party.jpg",
    "People's Trust Party": "peoples trust party.jpg",
    "Maendeleo Chap Chap": "maendeleo chap chap party.jpg",
    "Democratic Congress": "democratic congress party.png",
    "Liberal Democratic Party": "liberal democratic party.jpg",
    "Green Congress of Kenya": "green congress of kenya.jpg",
    "National Liberal Party": "national liberal party.jpg",
    "Movement for Democracy and Growth": "movement for democracy and growth.jpg",
    "Alternative Leadership Party Of Kenya": "alternative leadership party of kenya.jpg",
    "Ukweli Party": "ukweli party.png",
    "Empowerment and Liberation Party": "empowernment and liberation party.jpg",
    "Third Way Alliance Kenya": "third way alliance kenya.jpg",
    "Justice and Freedom Party of Kenya": "justice and freedom party of kenya.png",
    "Grand Dream Development Party": "grand dream development party.jpg",
    "United Green Movement": "united green movement party.png",
    "Usawa Kwa Wote": "usawa kwa wote party.jpg",
    "United Progressive Alliance": "united progressive alliance party.jpg",
    "The Service Party": "the service party.png",
    "National Ordinary People Empowerment Union": "national ordinary people empowernment union.jpg",
    "National Reconstruction Alliance": "national reconstruction alliance party.jpg",
    "Democratic Action Party-Kenya": "democratic action party.jpg",
    "Party for Peace and Development": "party for peace and development.jpg",
    "Chama Cha Kazi": "chama cha kazi party.png",
    "Tujibebe Wakenya Party": "tujibebe wakenya party.png",
    "Kenya Union Party": "kenya union party.jpg",
    "Democratic National Alliance Party": "democratic national alliance party.jpg",
    "Pamoja African Alliance": "pamoja african alliance party.jpg",
    "Mabadiliko Party of Kenya": "mabadiliko party of kenya.jpg",
    "Entrust Pioneer Party": "entrust pioneer party.jpg",
    "Green Thinking Action Party": "green thinking action party.png",
    "National Democracy Expansion Party": "national democracy expansion party.jpg",
    "Unified Change Party": "unified change party.jpg",
    "Universal Unity Party": "universal unity party.png",
    "Chama ya Mapatano of Kenya": "chama ya mapatano kenya.png",
    "The Equitable Party": "the equitable party.jpg",
    "Azimio la Umoja One Kenya Coalition Party": "azimio la umoja one coalition party.png",
    "The We Alliance Party": "the we alliance party.jpg",
    "Democracy for the Citizens Party": "democracy for the citizens party.jpg",
    "National Economic Development Party": "national economic development party.png",
    "Party of Independent Candidate of Kenya": "party of independent candidates of kenya.jpg",
}

# Create new parties list with image paths
parties_with_images = []
matched_count = 0
unmatched = []

for party in parties_data['parties']:
    party_copy = party.copy()
    party_name = party['name']
    
    # Check manual mapping first
    if party_name in manual_mappings:
        image_file = manual_mappings[party_name]
        # Verify the file exists
        if (parties_folder / image_file).exists():
            party_copy['image'] = f"parties/{image_file}"
            matched_count += 1
        else:
            party_copy['image'] = None
            unmatched.append(party_name)
    else:
        party_copy['image'] = None
        unmatched.append(party_name)
    
    parties_with_images.append(party_copy)

# Create output data
output_data = {
    "country": parties_data['country'],
    "report_date": parties_data['report_date'],
    "total_registered_parties": parties_data['total_registered_parties'],
    "matched_images": matched_count,
    "unmatched_parties": len(unmatched),
    "parties": parties_with_images,
    "metadata": {
        **parties_data.get('metadata', {}),
        "image_mapping_date": "2026-02-09",
        "image_base_path": "parties/"
    }
}

# Save to new JSON file
with open('data/political-parties-with-images.json', 'w', encoding='utf-8') as f:
    json.dump(output_data, f, indent=2, ensure_ascii=False)

print(f"✓ Created political-parties-with-images.json")
print(f"  - Total parties: {len(parties_with_images)}")
print(f"  - Matched with images: {matched_count}")
print(f"  - Unmatched: {len(unmatched)}")

if unmatched:
    print(f"\nUnmatched parties ({len(unmatched)}):")
    for name in unmatched:
        print(f"  - {name}")
