import requests

API_URL = 'https://akabab.github.io/superhero-api/api/all.json'

def get_tallest_hero(gender: str, has_job: bool):
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        heroes = response.json()
    except requests.RequestException:
        return None
    
    best_hero = None
    max_height = -1
    
    for hero in heroes:
        hero_gender = hero.get("appearance", {}).get("gender", "-")
        if hero_gender != gender:
            continue
        
        work_status = hero.get("work", {}).get("occupation", "-")
        has_current_job = work_status not in ("-", "")
        if has_current_job != has_job:
            continue
        
        height_data = hero.get("appearance", {}).get("height", ["-", "-"])
        if len(height_data) < 2 or "cm" not in height_data[1]:
            continue
        
        height_str = height_data[1]
        
        try:
            current_height = int(height_str.replace(" cm", ""))
        except ValueError:
            continue
        
        if current_height > max_height:
            max_height = current_height
            best_hero = hero
            
    return best_hero
        